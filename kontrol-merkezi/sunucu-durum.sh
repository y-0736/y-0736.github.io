#!/usr/bin/env bash
# Read-only Debian server health report. No packages, services or settings are changed.
set -u
section(){ printf '\n===== %s =====\n' "$1"; }
section "HOST"
hostnamectl 2>/dev/null || hostname
printf 'Uptime: '; uptime -p 2>/dev/null || uptime
section "CPU"
lscpu 2>/dev/null | grep -E '^(Model name|CPU\(s\)|Architecture):' || true
section "MEMORY"
free -h 2>/dev/null || true
section "DISKS"
df -hT 2>/dev/null | awk 'NR==1 || $NF=="/" || $NF ~ /^\/mnt\// || $NF ~ /^\/media\//'
lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS 2>/dev/null || true
section "NETWORK"
ip -brief address 2>/dev/null || hostname -I 2>/dev/null || true
section "FAILED SERVICES"
systemctl --failed --no-legend 2>/dev/null || true
section "SELECTED SERVICES"
for service in ssh nginx apache2 mariadb docker smbd; do
  if systemctl list-unit-files "${service}.service" --no-legend 2>/dev/null | grep -q "${service}.service"; then
    printf '%-12s ' "$service"
    systemctl is-active "$service" 2>/dev/null || true
  fi
done
section "RECENT WARNINGS"
journalctl -p warning -n 8 --no-pager 2>/dev/null || true
section "DONE"
printf 'Report generated: '; date -Is
