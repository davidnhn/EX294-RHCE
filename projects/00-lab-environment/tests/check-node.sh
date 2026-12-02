#!/usr/bin/env bash
set -euo pipefail

node=${1:?Indiquez le nom de la VM contrôlée}
case "$node" in control|web01|web02|infra01) ;; *) exit 2 ;; esac

[[ $(hostnamectl --static) == "$node" ]]
[[ $(cat /etc/ex294-lab-id) == "ex294-lab:$node" ]]
[[ $(stat -c '%U:%G %a' /etc/ex294-lab-id) == 'root:root 644' ]]
[[ $(getenforce) == Enforcing ]]
getent passwd labadmin
systemctl is-active --quiet sshd
systemctl is-enabled --quiet sshd
/usr/bin/python3 -c 'import dnf, selinux, sys; assert sys.version_info[:2] == (3, 12)'
command -v curl
ip -br address
lsblk -o NAME,PATH,SIZE,TYPE,FSTYPE,MOUNTPOINTS,MODEL,SERIAL
if [[ $node == control ]]; then
    git --version
    /usr/bin/python3 -m pip --version
fi
printf '%s : identité, SELinux, SSH et Python vérifiés.\n' "$node"
