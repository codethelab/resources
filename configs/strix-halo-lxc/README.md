# Strix Halo GPU and NPU in an unprivileged Proxmox container

- **Piece:** "Share a Strix Halo GPU and NPU with an unprivileged Proxmox container" on codethelab.com (in review, not published yet)
- **Source:** Ran it. The settings come from a running system.
- **Status:** Hand-tested (2026-12-31) for the two check scripts. We read `container.conf` and the memory limits from the running system on that date. We haven't replayed the setup on a fresh install.
- **Last verified:** 2026-12-31
- **Tested on:** Minisforum MS-S1 MAX (Ryzen AI Max+ 395, 128 GB), Proxmox VE 9.3.1, kernel 7.0.14-26-pve, Ubuntu 26.04 LTS container
- **Not for you if:** you want to pass the GPU to a virtual machine. These files share it between the host and containers.

## What it is

The container settings, the kernel parameters for a 96 GiB GPU memory limit, and two read-only scripts that check the result.

| File | What it's for |
|---|---|
| `container.conf` | Lines for the container's config file on the host |
| `host-cmdline.txt` | Kernel parameters for the host |
| `check-host.sh` | Checks drivers, device nodes and the GPU memory limit |
| `check-container.sh` | Checks that a given user can open the devices |

## How to use it

1. On the host, add the parameters in `host-cmdline.txt` to the kernel command line and reboot. 25165824 pages of 4 KiB is 96 GiB, which suits a machine with 128 GB. Use a smaller number if yours has less.
2. On the host, run `sh check-host.sh`.
3. Look up the group IDs inside the container: `pct exec <id> -- getent group render video`.
4. Stop the container, add the lines from `container.conf` with your group IDs, and start it.
5. In the container, add the user that runs your models to `render` and `video`.
6. In the container, run `sh check-container.sh <user>` as root.

Our host also sets `amdgpu.gttsize=98304`. We left it out because the kernel documentation marks it as deprecated. We haven't booted without it.

## Changes

- 2026-12-31: created
