#!/bin/sh
# Read-only. Run in the container: can the user that runs your models open the devices?
# Usage: sh check-container.sh [user]    (as root, to check another user)
user=${1:-$(id -un)}
fail=0
# The shell's own test, not /usr/bin/test: on Ubuntu 26.04 that one said no to a user who had
# access through a supplementary group.
can_use() { as_user sh -c 'test -r "$1" && test -w "$1"' sh "$1"; }
as_user() { if [ "$user" = "$(id -un)" ]; then "$@"; else runuser -u "$user" -- "$@"; fi; }
if ! id "$user" >/dev/null 2>&1; then echo "FAIL  no user named $user"; exit 1; fi
for n in /dev/dri/renderD128 /dev/kfd /dev/accel/accel0; do
  if [ ! -c "$n" ]; then echo "FAIL  $n is missing"; fail=1; continue; fi
  owner=$(stat -c '%G (%g)' "$n")
  if can_use "$n"; then echo "ok    $user can use $n, group $owner"
  else echo "FAIL  $user cannot use $n, group $owner"; fail=1; fi
done
echo "info  locked memory limit in this shell: $(ulimit -l)"
exit $fail
