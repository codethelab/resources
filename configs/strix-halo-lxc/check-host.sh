#!/bin/sh
# Read-only. Run on the Proxmox host: is the driver loaded, and how much memory may the GPU use?
fail=0
for m in amdgpu amdxdna; do
  if [ -d "/sys/module/$m" ]; then echo "ok    module $m is loaded"; else echo "FAIL  module $m is not loaded"; fail=1; fi
done
for n in /dev/dri/renderD128 /dev/kfd /dev/accel/accel0; do
  if [ -c "$n" ]; then echo "ok    $n"; else echo "FAIL  $n is missing"; fail=1; fi
done
for f in /sys/class/drm/card*/device/mem_info_gtt_total; do
  [ -r "$f" ] || continue
  gtt=$(cat "$f"); vram=$(cat "${f%gtt_total}vram_total")
  echo "info  GPU memory: $((vram / 1073741824)) GiB reserved, $((gtt / 1073741824)) GiB shared"
done
if [ -r /sys/module/ttm/parameters/pages_limit ]; then
  pages=$(cat /sys/module/ttm/parameters/pages_limit)
  echo "info  ttm.pages_limit: $pages pages, $((pages * $(getconf PAGESIZE) / 1073741824)) GiB"
fi
exit $fail
