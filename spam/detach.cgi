#!/usr/local/bin/perl
# detach.cgi
# View one attachment from a message

use Socket;
require './spam-lib.pl';
&foreign_require("mailbox", "mailbox-lib.pl");
$folder = &spam_file_folder();
&disable_indexing($folder);

&ReadParse();
@mail = &mailbox::mailbox_list_mails_sorted($in{'idx'}, $in{'idx'}, $folder);
$mail = $mail[$in{'idx'}];
$mail || &error($mailbox::text{'view_egone'});
&mailbox::parse_mail($mail);
@sub = split(/\0/, $in{'sub'});
foreach $s (@sub) {
        # We are looking at a mail within a mail ..
	&mailbox::decrypt_attachments($mail);
        local $amail = &mailbox::extract_mail($mail->{'attach'}->[$s]->{'data'});
        &mailbox::parse_mail($amail);
        $mail = $amail;
        }
&mailbox::decrypt_attachments($mail);
$attach = $mail->{'attach'}->[$in{'attach'}];

local $type = lc($attach->{'type'} || 'application/octet-stream');
print "X-no-links: 1\n";
print "X-Content-Type-Options: nosniff\n";
if ($type eq 'text/html') {
	# Keep HTML previews isolated even if the text filters miss markup.
	print "Content-Security-Policy: sandbox; script-src 'none'; ".
	      "object-src 'none'; frame-src 'none'; base-uri 'none'; ".
	      "form-action 'none'\n";
	# Omit the Usermin referrer on links opened from the preview by default.
	print "Referrer-Policy: no-referrer\n";
	}
elsif ($type =~ /^text\// || $type =~ /(?:\/|\+)xml\z/ ||
       $type eq 'image/svg' || $type eq 'message/delivery-status') {
	# Display text and XML as plain text, never as active documents.
	$type = 'text/plain';
	}
elsif ($type !~ /\A(?:image\/(?:gif|jpeg|png|webp|bmp|avif|x-icon|vnd\.microsoft\.icon)|application\/pdf|(?:audio|video)\/[a-z0-9.+-]+)\z/) {
	# Only raster images, PDF and media may be served inline unsandboxed.
	$type = 'application/octet-stream';
	print "Content-Disposition: Attachment\n";
	}
print "Content-type: $type\n\n";
if ($type eq 'text/html') {
	# The spam viewer has no reply_mail.cgi, so keep mailto links intact.
	print &mailbox::safe_urls(&filter_javascript($attach->{'data'}), 1);
	}
else {
	print $attach->{'data'};
	}

