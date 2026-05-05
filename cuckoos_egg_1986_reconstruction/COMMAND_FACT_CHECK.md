# Command Fact Check

## BSD / Unix Commands

Use 4.2BSD/4.3BSD-style paths and commands.

Appropriate:

- `/etc/passwd` contains account records and password hashes on period Unix systems before shadow password files became standard.
- `/usr/adm/acct` is a plausible BSD process accounting file.
- `last` is appropriate for login history.
- `lastcomm` is appropriate for command accounting when process accounting is enabled.
- `sa` is appropriate for system accounting summaries.
- `who` displays active users.
- `finger` and remote `finger @host` were common early Internet/BSD reconnaissance tools.
- `telnet host` and `telnet host port` are appropriate from an Internet-connected Unix shell.
- `ftp host`, then `user`, `ls`, `get`, `quit` are appropriate.
- `grep`, `find`, `strings`, `cat`, `more`, `ls -l`, `ps aux`, `netstat -a`, and `date` are period-plausible.

Be careful:

- `id` is not reliable for a strict 4.2/4.3BSD feel, so prefer `whoami`.
- Avoid modern paths such as `/var/log/auth.log`.
- Avoid modern tools such as `nmap`, `ssh`, `john`, `sudo`, `bash`, `perl`, `python`, `netcat`.
- Avoid direct home-DOS telnet unless the scene explicitly establishes an Internet-connected Unix shell first.

## X.25 / TYMNET

Appropriate:

- `CONNECT 1200`
- `please type your terminal identifier`
- `A`
- `-NNNN-PPP-`
- `please log in:`

Use fictional host logins and numbers. Do not display real dial-in credentials or real historical access strings.

## GNU Emacs / Movemail

Historically correct:

- LBL had GNU Emacs movemail installed setuid root.
- The issue allowed root/system-manager privilege through misuse of the mail-moving helper.
- Stoll's article describes moving a script into a system area under a name executed later by the system.

Documentary representation:

- Show setuid file listing.
- Show a prepared small shell script.
- Show `movemail` moving/renaming it into system space.
- Show a root-run periodic utility executing later.
- Show admin-side detection with `lastcomm`, printer capture, and cron-file context.

Do not show:

- Exact final exploit path if not sourced.
- Exact crontab/atrun payload.
- Exact one-liner exploit.
- Modern Metasploit commands.

## VMS

The Cuckoo's Egg article says the intruder knew VMS as well as other systems, but this particular video should keep the main LBL exploit scene Unix-focused. If VMS appears, keep it as a short remote target attempt, not the core intrusion path.
