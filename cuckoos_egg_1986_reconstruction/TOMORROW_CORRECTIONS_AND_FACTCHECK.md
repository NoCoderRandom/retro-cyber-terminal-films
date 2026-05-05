# Tomorrow Corrections and Fact Check

Created before logging off so the next pass can start from the known issues instead of rediscovering them.

## Correction Pass Completed - 2026-05-05

The video has been updated from the 10-minute draft to a 15-minute documentary cut.

Completed items:

- Removed unsupported exact `Fri Aug  1 1986` screen dates from the initial discovery.
- Replaced `Hunter Hedges` with `Hunter` and removed unsourced named staff/person fields from early LBL screens.
- Replaced `dockmaster`, `white-sands`, `DBP`, `grep -ir`, `2>/dev/null`, `monitor -...`, `./run.daily -v`, and `ps -aux` from the rendered screenplay.
- Reworked the GNU Emacs `movemail` scene to show the documented mechanics: setuid-root `movemail`, prepared shell script, move/rename into system space, and later root-run periodic execution, without a copy-paste exploit payload.
- Replaced the bait filename with `SDINET`, removed unsourced Barbara Sherwin text, and kept the bait fictitious/government-styled rather than "classified."
- Added January 16, 1987 SDINET first-attempt trace, June 23, 1987 final SDINET trace, June 27, 1987 search summary, and February 15, 1990 conviction summary.
- Re-rendered `cuckoos_egg_1986_reconstruction.mp4`; local desktop copies are outside the repository and not tracked.

Verified output:

- Duration: `899.988000s`
- Video: `1280x720`, `24 fps`, H.264
- Audio: AAC stereo, max volume about `-13.6 dB`

The older checklist below is retained as source/context for what was fixed.

## Fact Check Pass - 2026-05-05

This pass checked the current video text against Stoll's CACM article, GNU/Emacs references, period TYMNET documentation, 4.3BSD manual material, Heise's KGB-Hack history, Guinness, Google Books/OverDrive book metadata, and the LA Times conviction report.

The draft is usable as a mood piece, but not yet documentary-grade. The biggest fixes are exact dates, names/handles, the `movemail` reconstruction, shell syntax, and avoiding unsourced host/account details.

### Confirmed Historical Spine To Keep

- Setting should be `Lawrence Berkeley Laboratory` / `LBL`. Do not call it a direct "UC Berkeley University hack" on screen.
- Discovery began in August 1986 from an accounting problem: a new account existed without matching billing information.
- A message from the National Computer Security Center reported an LBL-origin attempt through MILNET.
- LBL used line printers, recorders, serial-line monitoring, and real-time printed keystrokes. This is central and should stay.
- The intruder entered through X.25 ports and used LBL as a way station to ARPANET/MILNET.
- The trace first reached a nearby Tymnet dial-up port in Oakland, then a defense contractor modem pool in McLean, Virginia, then German network paths.
- Stoll reported about 450 computers attacked and more than 30 successful entries.
- The intruder tried common/default accounts such as `root`, `guest`, `system`, and `field`.
- Reconnaissance with `who` and `finger` is correct.
- Searches for `nuclear`, `sdi`, `kh-11`, and `norad` are correct.
- Password-file theft and dictionary comparison on the attacker's own system is historically correct.
- The SDI stinger/honeypot is correct: invented SDI files held the connection open long enough for the trace.

### Required Changes Before The Next Render

- Replace exact on-screen date `Fri Aug  1 1986` unless a primary source confirms that day. Stoll's article supports `August 1986`; it does not confirm August 1.
- Change period wording to `AUGUST 1986 - JUNE 1987` only for the investigation/trace window. If the video mentions arrest/conviction, use separate exact dates with source notes.
- Replace `Hunter Hedges` in `/etc/passwd` and user listings. `Hunter` is supportable as the hacker code name from book metadata, but `Hedges` looks like a password/clue from retellings, not the user's full name.
- Do not present fake GECOS fields as real people. Use `Hunter`, `Unauthorized Account`, or a clearly internal placeholder.
- Verify `Dave Cleveland` from the book before using him as an on-screen named person. Secondary summaries support him as Stoll's supervisor, but CACM does not name him.
- Verify `Paul Murray` and `Lloyd Bellknap` before adding them; secondary summaries support their phone-line assistance, but CACM does not name them.
- Verify `Joe Sventek`, `Sventek`, `Dockmaster`, and any NCSC/Dockmaster scene from the book before using exact account/host text. CACM only says National Computer Security Center and MILNET.
- Replace `white-sands` unless a source confirms that exact target in this case. Use generic `milnet-gw`, `army-host`, or source-confirmed site names.
- Replace `DBP TRACE` with `BUNDESPOST TRACE` or `DEUTSCHE BUNDESPOST TRACE`. `DBP` may be understandable, but the source phrasing is Bundespost/Deutsche Bundespost.
- Add Bremen carefully. CACM supports universities in Bremen and Karlsruhe plus a public dial-up modem in another German city. Heise supports University of Bremen, Datex-P, and Hannover NUI details.
- If naming Hannover, make it part of the later German trace, not the first LBL observation.
- Current `SDI-MEMO.1` is plausible but not sourced as an exact filename. Consider using `SDINET` as the visible bait label because Heise and the book metadata support SDINET/SDInet more strongly.
- Remove or soften `CLASSIFIED` wording inside fake files. CACM says the bait files were fictitious, protected, and full of government jargon; classified storage on those systems was not supposed to exist.
- Keep `1200 baud` where shown or implied; Heise and book summaries support 1200 baud in the LBL trace story.

### Movemail / Exploit Scene Corrections

- Keep `GNU Emacs` and `movemail`; this is the right vulnerability family.
- Stoll's CACM article says the intruder created a shell script, used the `movemail` facility to move/rename it into system space, disguised it as a utility periodically run by the system, and gained system-manager privileges when it was executed.
- The old GNU Emacs FAQ corroborates that LBL installed `etc/movemail` setuid root and that this allowed users to gain root privileges.
- Replace the current `at now + 1 minute` scene. It looks modern and is not what Stoll describes.
- 4.3BSD `cron` documentation supports `/usr/lib/crontab` and `/usr/lib/crontab.local` as period files checked by `cron`. Secondary technical retellings often identify the periodic utility as `atrun`, but this exact path should be checked against the book before rendering final on-screen commands.
- The next video should show the mechanics in historically faithful form, but avoid a clean copy-paste exploit one-liner. Good documentary staging:
  - setuid-root `movemail` is discovered,
  - a small shell script is prepared,
  - `movemail` is used to move/rename it into a protected system path,
  - a periodic root task executes,
  - admin-side `lastcomm`, printer capture, and file timestamps reveal the sequence.
- Do not use Metasploit, module names, CVE-style language, `sudo`, `bash`, Python, Perl, netcat, `ssh`, `nmap`, John, or modern exploit-framework phrasing.

### Unix Command Corrections

- Replace `grep -ir ...` with period-safe `find ... -exec grep -i ...`. Recursive `grep -r` is not right for a strict 1986 4.2/4.3BSD feel.
- Current `2>/dev/null` conflicts with visible `/bin/csh` style. Either switch that session to `/bin/sh` or omit stderr redirection. For on-screen clarity, omitting redirection is best.
- Replace `ps -aux` with either:
  - `ps aux` for Berkeley Unix style, or
  - `ps -eafg` when showing the intruder's AT&T Unix habits. Stoll specifically notes that the intruder used AT&T rather than Berkeley Unix commands.
- `whoami` is probably acceptable on BSD, but use sparingly.
- Keep `last`, `lastcomm`, `sa`, `ac`, `/usr/adm/acct`, `/etc/passwd`, `who`, `finger`, `telnet`, `ftp`, `more`, `cat`, `ls -l`, `strings`, and simple `grep -i`.
- Replace invented `monitor -line` and `monitor -file` commands with either:
  - screen labels for external hardware monitoring, or
  - an explicitly local LBL script name if we decide to make it a reconstruction.
- Replace invented `./run.daily -v` with visible accounting commands unless we clearly frame it as a local LBL accounting program. CACM does say the accounting program was locally developed, but does not name a command.
- Keep shell prompts consistent. If the session shows `/bin/csh`, use `%`; if root or Bourne shell is shown, use `#` or `$` and Bourne redirection only there.

### Names, Handles, And Aliases

Use these only when the scene is a later case-summary or German-trace screen, not in early LBL logs before identification.

- Clifford Stoll: confirmed source and author.
- Markus Hess: confirmed as the traced German hacker; Heise gives alias `Urmel`; Guinness also names Hess.
- Karl Koch: Heise gives alias `Hagbard Celine`; Guinness gives `Hagbard`.
- Hans Heinrich Huebner: Heise gives handle `Pengo`. Use `Huebner` as the ASCII transliteration of the umlauted German surname; on a 1980s terminal screen, use `Hans Heinrich Huebner`.
- Dirk-Otto Brezinski: Heise gives alias `DOB`. LA Times spells the surname `Brzezinski`; note the spelling conflict and avoid surname spelling on screen until we choose a source standard.
- Peter Carl: Heise gives alias `Pedro`.
- Sergej/Sergei: Heise uses `Sergej` for the East Berlin/KGB contact. English screens can use `Sergei` only if sourced from an English account.
- Barbara Sherwin: supported as the invented SDI secretary in book summaries, but not named in CACM. Verify from book before showing her name.
- `Hunter`: supportable as the hacker code name from publisher/book metadata.
- `Hedges`: do not use as a person name. Treat only as a possible password clue from secondary retellings unless confirmed from the book.

### Timeline Notes

- August 1986: LBL detection and first documented monitoring period from CACM.
- September 1986: Guinness frames the broader KGB Hack period as September 1986 to June 1987.
- January 16, 1987: Heise says Hess first tried to download the SDINET bait file.
- June 23, 1987: Heise says the third SDINET trace attempt identified a fixed line assignable to Markus Hess.
- June 27, 1987: Heise says police searched Hess's residence/workplace.
- June 29, 1987: Guinness says Hess was arrested.
- February 15, 1990: Guinness and LA Times support conviction/sentencing date.
- March 1989: LA Times says Hess, Peter Carl, and Dirk Brzezinski were arrested in March before the 1990 trial; this conflicts with "arrested June 29, 1987" depending on whether the source means first identification/search, arrest, or later espionage-case arrests. Avoid a simple one-line arrest claim unless the script distinguishes trace/search/arrest/conviction.

### Source Confidence

- Strongest source for LBL technical sequence: Clifford Stoll, CACM, May 1988.
- Strong source for `movemail` being installed setuid root at LBL: older GNU Emacs FAQ mirrors plus current GNU movemail behavior docs.
- Strong source for TYMNET prompts: 1982 TYMNET guide.
- Strong source for German handles and SDINET trace details: Heise/c't history article.
- Strong source for conviction: LA Times, February 15, 1990.
- Useful but secondary: Guinness, Google Books/OverDrive book metadata, Wikipedia-derived book summaries.
- Do not rely on modern exploit-framework pages for on-screen commands. They are useful only for identifying what modern reconstructions claim; the final documentary scene should be grounded in Stoll/book/period Unix manuals.

## User Direction For Next Cut

- The current video is good as a draft, but the GNU Emacs `movemail` section is too softened.
- Tomorrow's corrected version should show the real historical exploit mechanics used in the case, because this is a patched 1986-era issue and the goal is historian/documentary accuracy.
- Keep it time-accurate: no Metasploit, no modern exploit framework, no modern Linux commands, no `sudo`, no `ssh`, no `nmap`, no Python/Perl helpers.
- Show the exploit as a 1986/4.2BSD or 4.3BSD reconstruction, tied to setuid-root GNU Emacs `movemail` and the period root-run utility path described by Stoll.
- Do not add fourth-wall disclaimers or modern safety text inside the video.

## Immediate Correction: Movemail Scene

Current video shows:

- setuid-root `movemail`
- `strings ... | grep -i mail`
- a vague `movemail /usr/spool/mail/hunter .hold`
- `at now + 1 minute`
- root appears afterward

Problems:

- This is not exact enough for documentary/historian use.
- `at now + 1 minute` feels modern and is likely not the best 1986 BSD representation.
- Stoll's CACM article describes a script moved/renamed to masquerade as a utility periodically run by the system. The next version should reconstruct that more faithfully.
- Need verify the exact historical target from the book/article/reliable technical notes: likely an `atrun`/periodic root execution path, but do not rely on memory.

Tomorrow task:

1. Re-read the relevant Stoll CACM lines and, if possible, cross-check with *The Cuckoo's Egg* excerpt/technical commentary.
2. Replace the vague scene with exact period commands and files.
3. Keep commands visually readable and clearly 1986 Unix, not modern.

## Command Accuracy Issues Found In Current Video

These need correction before calling it ultra-realistic:

- `grep -ir ...` is too modern. Period BSD `grep` did not reliably have recursive `-r`. Replace with `find ... -exec grep -i ...`.
- `find / -name '*sdi*' -print 2>/dev/null` uses Bourne shell stderr redirection, but the displayed root account shell is `/bin/csh`. Either switch root shell to `/bin/sh` for that scene or use period/csh-appropriate handling, or omit stderr redirection.
- `monitor -line ...` and `monitor -file ...` are invented convenience commands. They are plausible local tools, but for strict realism show shell scripts, serial-device capture, printer attachment notes, or a named local LBL monitor program only if sourced.
- `./run.daily -v` is a plausible local accounting script but not sourced. Either present it clearly as a local LBL script or replace with `last`, `lastcomm`, `sa`, `ac`, and visible local accounting files.
- `ps -aux` should be double-checked for exact 4.2/4.3BSD style. Prefer `ps aux` if that is the period form.
- `tail -f /usr/adm/x25.cap` is probably fine, but verify against BSD manuals if we want high confidence.
- `whoami` is acceptable enough on BSD, but confirm exact availability for 4.2/4.3BSD. Avoid `id`.

## Historical Fact Checks Needed

Need primary-source or strong secondary-source confirmation for these exact on-screen details:

- Exact date of first discovery. Current video uses `Fri Aug 1 1986`. Stoll says August 1986; the exact day should be verified. If not confirmed, use only "August 1986" or a log-style approximate date.
- Account name `HUNTER` / `Hunter Hedges`. This is known from Cuckoo's Egg culture and later CTF references, but confirm from the book or a direct source before using as historical fact.
- The "Dockmaster/NCSC" complaint. Current video uses `dockmaster!security` and a MILNET complaint. CACM says a message from the National Computer Security Center reported an LBL-origin attempt through MILNET; verify exact wording/host if possible.
- The trace chain labels:
  - LBL X.25 port
  - Oakland Tymnet dial-up port
  - McLean, Virginia defense contractor modem pool
  - West Germany
  - Bremen / Hannover
  Need verify which parts came from Stoll CACM vs later book summaries, and phrase accordingly.
- The final arrest/case timeline if added later: Hess arrest commonly listed as June 29, 1987; conviction February 15, 1990. Current video only says period August 1986-June 1987.
- Whether the video should say "Lawrence Berkeley Laboratory" or "Lawrence Berkeley National Laboratory." During the case, "Lawrence Berkeley Laboratory" is the period-correct name used in Stoll's 1988 article.

## Current Video Accuracy: Good Parts

Keep these:

- No Metasploit or modern exploit framework appears.
- No GUI, no scanlines, no fourth-wall text.
- The case is correctly framed around Lawrence Berkeley Laboratory, not UC Berkeley directly.
- X.25/Tymnet-style access is appropriate.
- `please type your terminal identifier`, `A`, node/port identifier, and `please log in:` match period Tymnet documentation.
- Admin-side printer/line monitoring is central to Stoll's documented method.
- `last`, `lastcomm`, `/usr/adm/acct`, `/etc/passwd`, `who`, `finger`, `telnet`, `cat`, `more`, `ls -l` are period-plausible.
- SDI stinger / honeypot concept is historically correct.

## Current Video Accuracy: Needs More Care

- Some hostnames/IPs are illustrative placeholders. For historian use, either label them as reconstructed internal labels in notes or replace with sourced names where available.
- The `26.x.x.x` addresses visually imply historical ARPANET/MILNET. Verify exact address usage or use hostnames only.
- The video shows a successful `guest` login to a remote "white-sands" host. Stoll reported guest/default-account successes generally, but this exact target/session should be treated as a reconstructed composite unless sourced.
- The phrase `DBP TRACE` should probably be expanded or replaced with `BUNDESPOST TRACE` for clarity, unless `DBP` is verified as a period log abbreviation.

## Build/Technical Notes

- Python audio mixer failed on the 10-minute cut due memory pressure. The build script has been patched to use ffmpeg audio mixing instead.
- Final current file: `cuckoos_egg_1986_reconstruction.mp4`
- Smaller HEVC copy: `cuckoos_egg_1986_reconstruction_x265.mp4`
- Current verified duration: about `899.99s`.
- Current audio peak after fix: about `-13.6 dB`.

## Source List To Reopen Tomorrow

- Clifford Stoll, "Stalking the Wily Hacker," Communications of the ACM, May 1988:
  https://nsarchive.gwu.edu/sites/default/files/documents/5626281/Clifford-Stoll-Communications-of-the-ACM.pdf
- National Security Archive metadata page:
  https://nsarchive.gwu.edu/document/17601-clifford-stoll-communications-acm
- GNU Emacs FAQ on the Cuckoo's Egg movemail incident:
  https://www.gnu.org/software/emacs/manual/html_node/efaq/Security-risks-with-Emacs.html
- Note: the current GNU FAQ page has been shortened and may not show the older Cuckoo's Egg wording. Older FAQ mirrors preserve the `movemail` incident text:
  https://www.opennet.ru/docs/FAQ/soft/GNU-Emacs-FAQ/part3.html
  https://flex.phys.tohoku.ac.jp/texi/faq/faq_140.html
- GNU Emacs manual on `movemail` behavior:
  https://ftp.gnu.org/old-gnu/Manuals/emacs-20.7/html_node/emacs_360.html
- TYMNET reference guide:
  https://archive.computerhistory.org/resources/text/Tymshare/tymshare_tymnet_pamphlet.1982.102638883.pdf
- TYMNET prompt examples from search/opened guide:
  https://archive.computerhistory.org/resources/text/Tymshare/tymshare_tymnet_pamphlet.1982.102638883.pdf
- Heise/c't KGB-Hack history, names/handles, SDINET/Datex-P/Hannover trace:
  https://www.heise.de/select/ct/2018/27/1541306985096694
- Heise "Urmel geht ins Netz", trace dates and 1200-baud/Tymnet detail:
  https://www.heise.de/news/Vor-20-Jahren-Urmel-geht-ins-Netz-143289.html
- Guinness World Records KGB Hack date range, Hess/Koch aliases, arrest/conviction summary:
  https://www.guinnessworldrecords.com/world-records/612868-first-incident-of-cyber-espionage
- LA Times conviction/sentencing report, February 15, 1990:
  https://www.latimes.com/archives/la-xpm-1990-02-15-mn-1231-story.html
- Google Books metadata for *The Cuckoo's Egg*, `Hunter` code name:
  https://books.google.com/books/about/The_Cuckoo_s_Egg.html?id=bBwPteCmsuIC
- 4.3BSD `cron` manual, `/usr/lib/crontab` and `/usr/lib/crontab.local`:
  https://retro11.de/ouxr/43bsd/usr/man/cat8/cron.0.html
- 4.3BSD `find` manual, `-exec` and `-print`:
  https://www.retro11.de/ouxr/43bsd/usr/man/cat1/find.0.html
