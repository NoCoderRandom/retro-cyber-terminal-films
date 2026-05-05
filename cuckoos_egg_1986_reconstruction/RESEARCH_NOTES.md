# Cuckoo's Egg / LBL 1986 Reconstruction Notes

## Working Scope

This video reconstructs the Lawrence Berkeley Laboratory intrusion case documented by Clifford Stoll, especially the 1986-1987 trace of Markus Hess. The user originally called it "Berkeley University"; the historically precise setting is Lawrence Berkeley Laboratory in Berkeley, California, not a simple UC Berkeley campus hack.

Target length: 15 minutes.

Target style: realistic terminal-screen documentary reconstruction, alternating between:

- Attacker perspective: dial-up through public packet networks, Unix shell sessions, account guessing, file browsing, and non-operational representation of the GNU Emacs movemail privilege-escalation path.
- Admin perspective: LBL accounting discrepancy, process/accounting log checks, external serial-line print monitoring, alarms/pager, line trace coordination, and the SDI honeypot/stinger.

## Primary Historical Spine

Primary source: Clifford Stoll, "Stalking the Wily Hacker," Communications of the ACM, Vol. 31 No. 5, May 1988.

Key facts from that article:

- In August 1986, LBL detected a break-in after an accounting error and an unauthorized account without billing information.
- LBL installed line printers and recorders on incoming ports and captured the intruder's keystrokes.
- The intruder used a bug in GNU Emacs to obtain system-manager privileges.
- The incoming traffic arrived through X.25 ports.
- LBL initially traced activity to a Tymnet dial-up port in Oakland, then to a defense contractor modem pool in McLean, Virginia, and eventually toward West Germany.
- The intruder used LBL as a way station to reach ARPANET/MILNET and other networks.
- Stoll reported about 450 attempted computers and more than 30 successful entries.
- The attacker tried common/default accounts such as root, guest, system, and field, and used `who` and `finger` to discover logged-in users/account names.
- Searches included terms such as nuclear, SDI, KH-11, and NORAD.
- The attacker searched for plaintext passwords in files and mail.
- The GNU Emacs weakness involved a setuid-root movemail facility. Stoll describes the attacker creating a script, moving/renaming it into a system area, and waiting for a system-run utility path to grant system-manager privileges.
- LBL baited the intruder with invented SDI-related files. The intruder stayed connected for more than an hour reading them, giving telephone technicians time to complete a trace.

Important exact source:

- https://nsarchive.gwu.edu/sites/default/files/documents/5626281/Clifford-Stoll-Communications-of-the-ACM.pdf

## Secondary Corroboration

- The GNU Emacs FAQ confirms the Cuckoo's Egg/LBL movemail incident: LBL had installed `etc/movemail` setuid root; movemail was not designed for that situation; users could get root privileges.
- Rapid7's historical module notes the issue as an Emacs movemail privilege escalation documented in The Cuckoo's Egg, disclosed circa August 1986. This confirms the broad vulnerability class but should not be used to put working exploit commands in the video.
- Period TYMNET documentation shows real prompts:
  - `please type your terminal identifier`
  - terminal identifier commonly `a` / `A`
  - `please log in:`
  - node/port identifiers like `-NNNN-PPP-`
- Period TELENET/PAD documentation shows `TERMINAL=` prompts and `@` command prompts, but this case specifically emphasizes X.25/Tymnet-style paths.

Sources:

- Stoll CACM PDF: https://nsarchive.gwu.edu/sites/default/files/documents/5626281/Clifford-Stoll-Communications-of-the-ACM.pdf
- National Security Archive metadata page: https://nsarchive.gwu.edu/document/17601-clifford-stoll-communications-acm
- GNU Emacs FAQ, security risks with Emacs: https://www.gnu.org/software/emacs/manual/html_node/efaq/Security-risks-with-Emacs.html
- GNU Emacs old manual, movemail behavior: https://ftp.gnu.org/old-gnu/Manuals/emacs-20.7/html_node/emacs_360.html
- TYMNET access prompt examples: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000MK98.TXT
- TYMNET reference guide via Computer History Museum: https://archive.computerhistory.org/resources/text/Tymshare/tymshare_tymnet_pamphlet.1982.102638883.pdf
- BSD accounting command references: `last`, `lastcomm`, `sa`, `accton`, `/usr/adm/acct` are appropriate for period Unix accounting context.

## Documentary Constraints

Do not include a working exploit recipe. The video may show:

- Setuid root `movemail` is present.
- Attacker recognizes it as an old Emacs mail helper.
- Admin monitor flags "movemail invoked against system area".
- Admin reconstruction notes "script placed where a periodic root task would execute it".
- Root access appears afterward.

The video should not show:

- Exact modern exploit module commands.
- Exact command line that writes a privileged cron/atrun payload unless directly sourced.
- Any copy-pasteable privilege-escalation payload.

This keeps the video historically accurate without becoming a usable exploit tutorial.

## Period-Appropriate Commands

Attacker-side Unix:

- `who`
- `finger`
- `finger @host`
- `last`
- `ls -l`
- `cat`
- `more`
- `grep -i`
- `find`
- `strings`
- `ftp`
- `telnet`
- `su`
- `passwd`
- `ps`
- `date`
- `script` / local capture is plausible, but not necessary.

Admin-side Unix:

- `date`
- `who`
- `last`
- `lastcomm`
- `sa`
- `ac`
- `ps aux`
- `netstat -a`
- `grep`
- `tail`
- `diff`
- `awk` / `sed`
- `ls -l /dev/tty*`
- `/etc/accton /usr/adm/acct` or checking `/usr/adm/acct` is period-plausible.

Admin hardware monitoring:

- Serial-line printer/tee monitoring is historically central.
- Use screen text such as:
  - `OFF-LINE RS232 MONITOR: X25 PORT 13`
  - `PRINTER 4 ACTIVE`
  - `PAGER DIALER: OPERATOR NOTIFIED`
  - `TRACE REQUEST: TYMNET NOC`

## Visual Tone

- Black background, no scanlines.
- Monospace green/amber phosphor text.
- No fourth-wall text and no disclaimers inside the video.
- Use realistic terminals, not GUI overlays.
- Enough blank time to read every block.
- Use small section headers as terminal/operator labels only.
