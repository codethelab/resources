# DNS race: does your backup DNS server beat your ad blocker?

- **Piece:** "A backup DNS server can undo your ad blocker" on codethelab.com (in review, not published yet)
- **Source:** Ran it
- **Status:** Hand-tested (2026-12-31)
- **Last verified:** 2026-12-31
- **Tested on:** AdGuard Home 0.107.77 over Tailscale 1.106.4 (1.98.10 on the desktop), from a Mac on another network, a wired Linux desktop at home, and the Proxmox VE 9.3.1 host that runs AdGuard Home
- **Not for you if:** your filter answers blocked names with an address other than `0.0.0.0` or `127.0.0.1`. The script would count those as not blocked.

## What it is

`dns-race.py` asks two DNS servers for the same name at the same moment and counts which one answers first. It needs Python 3 and nothing else. It sends ordinary lookups and changes no settings.

## How to use it

```sh
python3 dns-race.py <your filter's address> 1.1.1.1 --rounds 200
```

Run it at home, then from another network with your VPN on. Use `--names` to test names your own lists block.

| Column | Meaning |
|---|---|
| `rounds` | Rounds where both servers answered |
| `filter_blocked` | Rounds where the filter blocked the name. A name that doesn't exist counts too. |
| `backup_resolved` | Rounds where the backup returned a real address |
| `backup_first` | Rounds where the backup answered first |
| `filter_ms`, `backup_ms` | Median reply time in milliseconds |
| `lost` | Rounds where either server didn't answer within 2 seconds |

The script uses plain DNS over UDP. Tailscale sends lookups to public servers such as Cloudflare over HTTPS, so its own timing will differ.

Our numbers are in `results-2026-12-31.csv`. The `where` column is ours; the script doesn't print it.

## Changes

- 2026-12-31: created
