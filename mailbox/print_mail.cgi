#!/usr/local/bin/perl
# Display a message for printing
use strict;
use warnings;
no warnings 'redefine';
no warnings 'uninitialized';
our (%text, %in, %userconfig);

our $trust_unknown_referers = 1;
require './mailbox-lib.pl';
&ReadParse();

# Get the folder
&set_module_index($in{'folder'});
my @folders = &list_folders();
my ($folder) = grep { $_->{'index'} == $in{'folder'} } @folders;
$folder || &error($text{'view_efolder'});

# Get the mail
my $mail = &mailbox_get_mail($folder, $in{'id'}, 0);
$mail || &error($text{'view_egone'});
&parse_mail($mail);
foreach my $s (split(/\0/, $in{'sub'})) {
	&decrypt_attachments($mail);
	my $amail = &extract_mail(
			$mail->{'attach'}->[$s]->{'data'});
	&parse_mail($amail);
	$mail = $amail;
	}
&decrypt_attachments($mail);
my ($textbody, $htmlbody, $body) = &find_body($mail, $userconfig{'view_html'});

my $mail_charset = &get_mail_charset($mail, $body);
if (&get_charset() eq 'UTF-8' && &can_convert_to_utf8(undef, $mail_charset)) {
	$body->{'data'} = &convert_to_utf8($body->{'data'}, $mail_charset);
	}
else {
	no warnings "once";
	$main::force_charset = $mail_charset;
	use warnings "once";
	}

my $title = &convert_header_for_display($mail->{'header'}->{'subject'});
if (!$body || $body ne $htmlbody) {
	&ui_print_header(undef, $title);
	&show_mail_printable($mail, $body, $textbody, $htmlbody);
	print "<script>window.addEventListener('load', () => window.print());</script>\n";
	&ui_print_footer();
	exit;
	}

# Skip theme navigation so the referrer check can still identify the print page.
&PrintHeader($main::force_charset // &get_charset());
print "<!doctype html><html><head><title>$title</title></head><body>\n";
my $mode = $userconfig{'view_images'};
$mode = 1 if ($mode !~ /^[0-3]$/);
my $detach = "detach.cgi?id=".&urlize($in{'id'})."&folder=".&urlize($in{'folder'}).
	     join("", map { "&sub=".&urlize($_) } split(/\0/, $in{'sub'}));
&show_mail_printable($mail, $body, $textbody, $htmlbody, $mode, $detach);
print <<'EOF';
<script>
window.addEventListener('load', async function() {
    const frame = document.getElementById('mail-print');
    const doc = frame.contentDocument;
    // Wait for images to load, even if some fail.
    const server = frame.classList.contains('mode-3');
    await Promise.allSettled(Array.from(doc.images, async img => {
        img.loading = 'eager';
        const url = img.dataset.presrc || img.getAttribute('src');
        if (server && /^https?:\/\//i.test(url)) {
            const response = await fetch('xhr.cgi?action=fetch&type=download&subtype=blob&url=' +
                                         encodeURIComponent(url));
            if (!response.ok) return;
            img.src = URL.createObjectURL(await response.blob());
        }
        if (img.hasAttribute('src')) await img.decode();
    }));
    frame.style.height = doc.documentElement.scrollHeight + 'px';
    // Print the frame directly so the text wraps to the paper width.
    frame.contentWindow.print();
});
</script>
</body></html>
EOF
