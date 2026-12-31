#!/usr/bin/env python3
"""Race two DNS servers on the same names and show which one answers first.

Read-only: it sends ordinary DNS lookups (type A, over UDP) and changes nothing.
Usage: python3 dns-race.py FILTER BACKUP [--rounds N] [--names a.com,b.com]
FILTER is your ad-blocking DNS server. BACKUP is the one you'd list beside it.
"""
import argparse, os, select, socket, statistics, struct, time

TIMEOUT = 2.0


def build(name):
    qid = os.urandom(2)
    labels = b"".join(bytes([len(p)]) + p.encode() for p in name.strip(".").split("."))
    return qid, qid + struct.pack(">HHHHH", 0x0100, 1, 0, 0, 0) + labels + b"\0\0\1\0\1"


def skip_name(buf, pos):
    while buf[pos]:
        if buf[pos] >= 0xC0:
            return pos + 2
        pos += buf[pos] + 1
    return pos + 1


def verdict(buf):
    """Return 'blocked', 'resolved' or 'error' for one reply."""
    rcode = buf[3] & 15
    if rcode == 3:
        return "blocked"  # NXDOMAIN, which some filters use for blocked names
    if rcode:
        return "error"
    answers = struct.unpack(">H", buf[6:8])[0]
    pos = skip_name(buf, 12) + 4
    addresses = []
    for _ in range(answers):
        pos = skip_name(buf, pos)
        kind, _, _, size = struct.unpack(">HHIH", buf[pos:pos + 10])
        if kind == 1:
            addresses.append(socket.inet_ntoa(buf[pos + 10:pos + 14]))
        pos += 10 + size
    if not addresses or all(a in ("0.0.0.0", "127.0.0.1") for a in addresses):
        return "blocked"
    return "resolved"


def race(servers, name):
    """Ask both servers at once. Return {server: (milliseconds, verdict)}."""
    pending, results = {}, {}
    for server in servers:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.connect((server, 53))
        qid, packet = build(name)
        pending[sock] = (server, qid, time.perf_counter())
        sock.send(packet)
    deadline = time.perf_counter() + TIMEOUT
    while pending and time.perf_counter() < deadline:
        ready, _, _ = select.select(list(pending), [], [], deadline - time.perf_counter())
        now = time.perf_counter()
        for sock in ready:
            server, qid, start = pending[sock]
            try:
                reply = sock.recv(4096)
            except OSError:
                del pending[sock]
                sock.close()
                continue
            if reply[:2] == qid:
                results[server] = ((now - start) * 1000, verdict(reply))
                del pending[sock]
                sock.close()
    for sock in pending:
        sock.close()
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("filter")
    parser.add_argument("backup")
    parser.add_argument("--rounds", type=int, default=50)
    parser.add_argument("--names", default="doubleclick.net,googleadservices.com")
    args = parser.parse_args()
    servers = [args.filter, args.backup]
    print("name\trounds\tfilter_blocked\tbackup_resolved\tbackup_first\tfilter_ms\tbackup_ms\tlost")
    for name in args.names.split(","):
        race(servers, name)  # warm both caches; not counted
        rows = []
        for i in range(args.rounds):
            rows.append(race(servers if i % 2 else servers[::-1], name))
            time.sleep(0.05)
        both = [r for r in rows if len(r) == 2]
        if not both:
            print(f"{name}\t{args.rounds}\tno round had both answers")
            continue
        f = [r[args.filter] for r in both]
        b = [r[args.backup] for r in both]
        print(name, len(both), sum(v == "blocked" for _, v in f), sum(v == "resolved" for _, v in b),
              sum(y[0] < x[0] for x, y in zip(f, b)),
              f"{statistics.median(m for m, _ in f):.1f}", f"{statistics.median(m for m, _ in b):.1f}",
              args.rounds - len(both), sep="\t")


if __name__ == "__main__":
    main()
