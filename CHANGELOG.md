## Changelog
#### 2.591 (December 30, 2026)
* Fix HTML emails running actions as the logged-in user when opened, such as emptying the inbox
* Fix command injection through GnuPG key names when exporting keys, editing owners or changing trust levels
* Fix links on other websites running scripts in a logged-in user's inbox
* Fix spam messages running scripts or opening pages as the logged-in user through their attachments
* Fix scripts hidden in attachment names running in the image slideshow
* Fix links in plain-text emails acting as the logged-in user, and open web links in a new window
* Fix inline email images loading without a Referer header
* Fix missing images and clipped text in HTML email printouts

#### 2.590 (December 21, 2026)
* Fix unescaped host name in HTTP tunnel connection errors
* Fix garbled Japanese system information labels
* Fix escape text from a calendar invite

#### 2.580 (November 21, 2026)
* Fix command injection in mailbox folder deletion, unsafe attachment previews and path traversal in attachment ZIP downloads [#142](https://github.com/webmin/usermin/issues/142)
* Fix IMAP batch folder deletion and handling of quoted and UTF-7 folder names
* Fix garbled characters in plain-text copies of UTF-8 and Latin-1 HTML mail and use the standard UTF-8 charset label in outgoing mail [forum.virtualmin.com/t/138349](https://forum.virtualmin.com/t/138349)
* Fix slow mailbox browsing, searches, unread counts, flag updates and attachment handling [webmin#2902](https://github.com/webmin/webmin/pull/2902) [#141](https://github.com/webmin/usermin/pull/141)

#### 2.570 (September 20, 2026)
* Add support for editing the email signature in HTML format using the built-in editor, including inline images
* Fix the signature being added again when re-editing a saved draft
* Update the Authentic theme to the latest version with various improvements:
  - Add support for HTML signatures in Usermin
  - Fix light palette layout gaps to be slightly tighter to match dark palette better
  - Fix data tables and their filter to be restored fully functional on history back navigation
  - Fix history back navigation after a full page reload
  - Fix disabled checked checkboxes showing a cross instead of a checkmark
  - Fix theme authorization to use explicit Webmin module ACLs for privileged actions
  - Fix mail server credentials being exposed in Usermin responses

#### 2.560 (August 20, 2026)
* Fix Usermin server connections that open but never send a request, preventing them from waiting indefinitely [webmin#2815](https://github.com/webmin/webmin/pull/2815)
* Fix automatic reply message and reply tracking to keep working after a user's home directory changes [#126](https://github.com/webmin/usermin/issues/126)
* Fix custom reply tracking file being reset to the default when editing an automatic reply
* Update the Authentic theme to the latest version with various improvements:
  - Fix change detection and submission for forms using grouped bottom action buttons
  - Fix login page front side clipping and flip animation for long welcome messages
  - Fix opening the wrong directory in Terminal for domain owners in File Manager
  - Fix disallowed entry handling in File Manager [forum.virtualmin.com/t/137654](https://forum.virtualmin.com/t/extra-admin-file-manager-permissions/137654?u=ilia)
  - Fix inline images not displaying when printing emails in Usermin
  - Fix bottom page action buttons wrapping and alignment

#### 2.552 (July 26, 2026)
* Update the Authentic theme to the latest version with various improvements:
  - Add improved support for the upcoming Virtualmin Podman plugin
  - Fix mail compose panel styling and sizing on initial load in Usermin

#### 2.551 (July 16, 2026)
* Fix to recognize hex numeric HTML entities to work in various elements
* Fix SELinux labeling for Usermin runtime data
* Update the Authentic theme to the latest version with various improvements:
  - Fix inconsistent gaps around rounded UI elements
  - Fix CPU usage values exceeding 100% in the dashboard
  - Fix File Manager remote downloads to respect download address restrictions
  - Fix spacing in the login page welcome message

#### 2.550 (June 28, 2026)
* Update Usermin systemd service unit to run without forking
* Update session handling to improve security, which will require users to re-authenticate after upgrading
* Update the Authentic theme to the latest version with various improvements and fixes:
  - Add ability to always show available dashboard panels in theme configuration
  - Fix theme UI helpers to escape generated markup more safely
  - Fix editor save handling, clean-state indication and dirty reload guard
  - Fix popover positioning, z-index and border color for help bubbles
  - Fix the active product switch border in the navigation menu for the dark palette
  - Fix search-result all-items delete in File Manager
  - Fix search-result delete ordering in File Manager
  - Fix to speed up search-result deletion cleanup in File Manager

#### 2.540 (May 12, 2026)
* Fix key signing with modern GnuPG

#### 2.530 (March 24, 2026)
* Update Authentic theme to the latest version with various improvements and fixes:
  - Add a new airy button style to the light palette to match the dark one  
  - Fix to optimize stats server to reduce WebSocket memory usage  
  - Fix the real-time follow indicator when viewing the journal  
  - Fix regex-based match highlighting when viewing the journal  
  - Fix mail compose panel sizing in HTML mode on low-DPR screens  
  - Fix display of the 2FA QR code in the dark palette

#### 2.521 (January 25, 2026)
* Fix to make upload tracking work correctly in all situations and on all systems
* Update Xterm.js to the latest version with lots of improvements and fixes
* Update Authentic theme to the latest version with various improvements and fixes:
  * Fix the support for the cloned Terminal module
  * Fix error handling for file uploads when the user is out of quota or the system is out of disk space in the File Manager module
  * Fix to stop loading full file into memory for upload check to prevent memory leak on large uploads in the File Manager module
  * Fix to permanently save the state of the navigation menu and right-side slider when toggled

#### 2.520 (January 9, 2026)
* Fix issues for German and Farsi translations
* Update Authentic theme to the latest version with various improvements and fixes:
  * Add support for multiple scrollable tabs in the File Manager
  * Fix displaying of the right-side toolbar in File Manager when using Safari
  * Fix to print menu separator when no virtual servers are added yet in Virtualmin
  * Fix bugs in white palette
  * Fix exported file name in data tables

#### 2.510 (November 23, 2025)
* Update the Authentic theme to the latest version with various improvements and fixes:
  - Add a range slider to adjust content page margins more precisely
  - Add an option to enable rounded corners for content page
  - Add more customization options for pie charts
  - Fix to increase clickable area for checkboxes in File Manager
  - Fix to correct rotation of pin and unpin button for right side slider
  - Fix color of selected items in the multiselect dropdown
  - Fix to improve the visibility of disabled checkboxes
  - Fix to send saved params in the post body when saving theme configuration
    [More details...](https://github.com/webmin/authentic-theme/releases/tag/26.20)

#### 2.500 (November 9, 2025)
* Add a major Authentic theme UI update with lots of visual and structural improvements for a smoother and more modern experience
[More details...](https://forum.virtualmin.com/t/authentic-theme-version-26-00-release-overview/135755?u=ilia)

#### 2.420 (October 4, 2025)
* Fix to make sure the mail URL uses a well-known host name [security]
* Fix to avoid using short hostname in HTTPS redirects when an FQDN is available
* Update the Authentic theme to the latest version with various fixes:
  - Fix the text color when reading email in the Read User Mail module [webmin#2555](https://github.com/webmin/webmin/issues/2555)
  - Fix to ensure the selected color palette is correctly stored when changed manually [webmin#2552](https://github.com/webmin/webmin/issues/2552)
  - Fix spinner color in toast messages for dark palette
  - Fix other bugs and add various small improvements

#### 2.400 (September 4, 2025)
* Add support for IMAP through a local command if enabled in configuration
* Update the Authentic theme to the latest version with various improvements and fixes:
  - Add support to automatically set the color palette based on OS or browser preferences
  - Add improvements to tooltips in dark palette
  - Change the default shortcut key for toggling the light/dark palette
  - Change the default shortcut key for toggling right slider
  - Change wording to use "shortcut" instead of "hotkey"
  - Change the default maximum column width
  - Fix navigation menu load in proxy mode #2502
  - Fix navigation menu to always stay in sync with the product switch
  - Fix sporadic issue where the navigation menu disappeared and the content page was shifted
  - Fix info alert text color and button color in the dark palette
  - Fix styling of checkboxes and radios for backup and restore pages in Virtualmin
  - Fix styling for extra backup destinations in Virtualmin
  - Fix advanced schedule display in the cron chooser in Virtualmin
    [More details...](https://github.com/webmin/authentic-theme/releases/tag/25.00)

#### 2.302 (June 9, 2025)
* Update the Authentic theme to the latest version with various fixes and improvements

#### 2.301 (June 2, 2025)
* Add support for password reset functionality on login page if enabled

#### 2.300 (May 25, 2025)
* Add support for enabling gender-neutral translations if supported by the language
* Fix to follow German translation rules that most people already accept
  
#### 2.203 (March 17, 2025)
* Fix permissions error when attempting to open a temp file for writing
* Fix to run `man` as `nobody` to prevent section param misuse in System Documentation module
* Update German translations

#### 2.202 (March 3, 2025)
* Add enhancements to module config saving to ensure reliability under all conditions
* Fix regression in MySQL/MariaDB database user permission assignment
* Update German translations

#### 2.201
* Fix to properly escape HTML in date fields
* Fix the line height of plain-text email body

#### 2.200
* Add ability to use zoom window in/out using standard hotkeys in Terminal module
* Fix Usermin manual installation using setup script
* Fix to enhance display support for Fetchmail module
* Updated Chinese translations
* Update German translations

#### 2.102
* Update the Authentic theme to the latest version with various fixes and improvements

#### 2.100
* Add support for parsing iCalendar event files in the Mailbox module
* Fix issues with Terminal module to correct text display problems in editor mode
* Fix to store Terminal module logs in the /var/webmin directory
* Fix to display the Spam folder nicely in the Mailbox module

#### 2.010
* Fix ProFTPd module to use actual UI library
* Fix to using the `qrencode` command to generate QR codes locally instead of the remote Google Chart API
* Update Authentic theme to the latest version

#### 2.001
* Add support for reading gzipped email messages
* Fix new signing key import on Debian and derivatives
* Fix print email functionality for Read User Mail module
* Fix various XSS related issues

#### 2.000
* Add the Terminal module to Usermin
* Add support for loading images via the server when reading mail
* Fix to properly stop Usermin #89
* Update Authentic theme to the latest version with new vertical column layout

#### 1.861
* Add ability to set shell character encoding and set `TERM` environmental variable in the new Terminal module
* Add various improvements to the Framed Theme (and renaming “Gray Framed Theme” to “Framed Theme”)
* Fix to remove RC4 from the list of strong ciphers
* Fix error handling in MySQL/MariaDB Database server module when executing SQL commands
* Fix bugs for modules granting anonymous access
* Update Authentic theme to the latest version

#### 1.860
* Add enforcement of HTTP Strict Transport Security (HSTS) policy in SSL enabled mode
* Add Mint Linux support
* Update Authentic theme to the latest version

#### 1.853
* Add better support for CentOS Stream Linux for new installs
* Add support for mirror and RAID volumes in the LVM module
* Update Authentic theme with bug fixes and improvements in File Manager and other areas

#### 1.840
* Add a number of small features and improvements
* Fix a critical security issue (CVE-2022-30708)

#### 1.834
* Bug fixes release

#### 1.833
* Bug fixes release

#### 1.832
* Add support for archive extraction and folder uploads in File Manager
* Update translations
* Update Authentic theme to the latest version

#### 1.830
* Bug fixes release

#### 1.823
* Bug fixes release  

#### 1.820
* Update translations
* Update Authentic theme to the latest version

#### 1.812
* Bug fixes for 2FA sign-in and other minor issues  

#### 1.810
* Improvements in MySQL user management
* Update Authentic theme to the latest version

#### 1.802
* Add automatic translations for all modules for all supported languages
* Update Authentic theme to the latest version

#### 1.791
* Update Authentic theme with improvements to File Manager and overall UI  

#### 1.780
* Add security vulnerability fixes (urgent upgrade recommended)  

#### 1.770
* Fix various bugs
* Update translations
* Update Authentic theme to the latest version

#### 1.741
* Translation updates (German, Catalan, Bulgarian)  
* Update Authentic theme to the latest version

#### 1.730
* Add numerous translation updates
* Add a major new version of the Authentic theme  

#### 1.630
* Add various translation improvements
* Fix to disables insecure SSLv2 and SSLv3 by default

#### 1.510
* Added the new Gray Framed Theme, and made it the default for new installs.

#### 1.500
* Added support for Ubuntu 12.04.

#### 1.460
* Major Dutch translation updates, thanks to Gandyman.

#### 1.440
* Catalan translation updates by Jaume Badiella.

#### 1.430
* Added a `robots.txt` file to block indexing of Usermin by search engines.

#### 1.410
* Dutch translation updates, thanks to Gandyman.

#### 1.400
* Improved Usermin's search function to include links to relevant help pages and UI text.
* Changed the layout of search results to match Webmin's style.

#### 1.380
* Catalan translation updates by Jaume Badiella.
* Converted all core modules to use the new `WebminCore` Perl module instead of `web-lib.pl`, improving memory use and load time.

#### 1.340
* Many Greek translation updates, thanks to Vagelis Koutsomitros.

#### 1.330
* Big Czech translation updates, thanks to Petr Vanek and the Czech translation team.
* Made all popups XSS-safe, removing the need for referrer protection that previously broke some browsers.
* Usermin session IDs are now stored as MD5 hashes to prevent session capture via `sessiondb` DBM.

#### 1.320
* Links from unknown referrers are now blocked by default to prevent XSS attacks. This may affect browsers that don’t supply a `Referer:` header.

#### 1.310
* Added a search box to the left frame of the blue theme for finding modules, config options, help pages, and text.
* Set an HTTP `Expires` header for all static content (images, CSS, etc.) to improve caching.
* Changed the error message shown when Webmin detects an unauthorized link from another webpage.

#### 1.280
* Added support for blocking users with too many failed login attempts, configurable in Webmin's Usermin Configuration module.

#### 1.260
* Improved support for automatic domain name prepending by checking the first and second parts of the hostname in the URL.
* Added support for Slam64 Linux.
* Fixed XSS vulnerabilities in `pam_login.cgi`.

#### 1.250
* Large file uploads are no longer read into memory by `miniserv.pl`.
* Changed the default theme for all installs to the new framed blue theme.
* Updated UI links (e.g., select all, invert selection) to include separators.

#### 1.190
* The `From:` address for feedback emails is now taken from the Read Mail module.
* Proxy settings configured in Webmin's Usermin Configuration module are now passed to Usermin via `http_proxy` and `ftp_proxy` environment variables.

#### 1.180
* Added support for DAV clients.

#### 1.170
* Fixed a potential security hole caused by a bug in Perl.

#### 1.160
* Replaced all calls to the `crypt()` function with code that uses the `Crypt::UnixCrypt` Perl module on systems where `crypt()` is broken.

#### 1.150
* Fixed a bug that could allow a remote attack if full PAM conversation mode was enabled.

#### 1.110
* Reduced the size of all subheadings in the default MSC theme.

#### 1.100
* Enabled password timeouts by default during Usermin installation or upgrades to protect against brute-force password attacks.

#### 1.090
* Added support for Solaris 10.
* Included additional translations for various languages and modules.
* Improved OS version handling for configuration files to reduce the number of standard config files.

#### 1.080
* Fixed a security hole in `maketemp.pl`, which could allow an attacker to overwrite critical system files by creating a symbolic link in `/tmp/.usermin` before installation (CVE bug CAN-2004-0559).
* When PAM authentication is used, expired passwords are now detected, and users are prompted to change them (if enabled in the Usermin Configuration module).

#### 1.070
* Fixed a security issue where an attacker could lock valid users by sending bogus usernames or passwords.
* Fixed a bug that prevented user limiting from working when Usermin was run from `inetd`.
