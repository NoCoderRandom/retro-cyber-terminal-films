# 15 Minute Screenplay Timeline

## 00:00-01:45 Admin: Accounting Error

LBL Unix console. Cliff/admin checks local accounting in August 1986 without showing an unsupported exact day.

Key screen beats:

- local accounting and login summaries with `sa`, `ac`, `last`, and `lastcomm`
- unpaid connect time: 9 seconds
- charge mismatch: `$0.75`
- account `hunter` has no billing address
- NCSC/MILNET complaint is generic, not a fictional Dockmaster host

## 01:45-03:50 Attacker: Dial-Up Through TYMNET/X.25

Attacker dials packet-network access at 1200 baud.

Key screen beats:

- `CONNECT 1200`
- `please type your terminal identifier`
- `A`
- `-3124-044-`
- `please log in:`
- fictional host/session identifier, not a real access credential
- Unix login attempts with `guest`, `field`, then a compromised/stale account
- `Hunter` appears as the account label; `Hunter Hedges` is removed

## 03:50-04:45 Admin: Printers and Line Monitors

Admin installs/arms off-line monitors using hardware labels rather than invented monitor commands.

Key screen beats:

- `X25 PORT 13 -> PRINTER 04 -> FLOPPY LOGGER`
- bidirectional RS-232 capture
- pager dialer armed
- live keystroke mirror from `/usr/adm/x25.cap`
- `ps aux`, not `ps -aux`

## 04:45-05:45 Attacker/Admin: GNU Emacs Movemail Incident

Show the historically documented mechanics without a copy-paste exploit recipe.

Attacker side:

- setuid-root `/usr/local/emacs/etc/movemail`
- `strings ... | grep -i spool`
- small shell script prepared in `/tmp`
- `movemail` moves/renames the script into system space
- a root-run periodic utility later executes
- root prompt appears

Admin side:

- `lastcomm movemail`
- `lastcomm sh root`
- `/usr/lib/crontab` and `/usr/lib/crontab.local` shown as period cron context
- telephone-only operator notes

## 05:45-07:45 Attacker/Admin: Pivoting and Traceback

Attacker uses LBL as a way station to ARPANET/MILNET-style hosts.

Key screen beats:

- `telnet milnet-gw`
- `finger @milnet-gw`
- generic `army-host`, not `white-sands`
- common/default accounts: `root`, `guest`, `system`, `field`
- period-safe `find ... -exec grep -i ...`
- trace chain: Oakland Tymnet PAD, McLean defense-contractor modem pool, international X.25 suspected

## 07:45-10:00 SDINET Stinger

LBL creates large fictitious SDI/SDINET bait files and watches the intruder read them.

Key screen beats:

- visible bait label: `SDINET`
- no `CLASSIFIED` language
- no unsourced Barbara Sherwin name
- January 16, 1987 first SDINET attempt
- one-hour connection compresses into timestamped monitor updates
- trace reaches University of Bremen path and a Hannover public telephone

## 10:00-11:00 Password Files and Targets

Broaden the documentary record beyond the single exploit.

Key screen beats:

- password files copied offsite
- later logins with English words and names
- searches for `nuclear`, `SDI`, `kh-11`, and `norad`
- Stoll's reported scale: about 450 computers attacked, more than 30 entered

## 11:00-12:00 German Trace Correlation

Show the investigation moving through German paths.

Key screen beats:

- full X.25 calling addresses
- Oakland and McLean are earlier hops, not the final source
- West Germany, Bremen, Karlsruhe, and another German dial-up city
- Bundespost technicians standing by for a long connection

## 12:00-13:10 Final SDINET Trace

June 23, 1987: third SDINET attempt identifies a fixed line assignable to Markus Hess.

Key screen beats:

- Datex-P / X.25 path held
- long SDINET transfer
- fixed line identified in Hannover
- `TRACE RESULT: MARKUS HESS alias URMEL`

## 13:10-14:20 Search and Prosecution Summary

Later case summary screen, separate from the 1986-1987 technical trace.

Key screen beats:

- June 27, 1987 search of Hess residence/workplace
- handles only in later case summary: Urmel, Pengo, Pedro, DOB, Hagbard Celine
- March 1989 wider KGB-hack arrests
- February 15, 1990 convictions reported for Hess, Peter Carl, and Dirk Brzezinski

## 14:20-15:00 Closing Screen

Short, readable ending:

- `TRACE COMPLETE`
- `LAWRENCE BERKELEY LABORATORY`
- `AUGUST 1986 - JUNE 1987`
- searches in 1987 and convictions reported February 15, 1990
- evidence: accounting, printer captures, line traces
