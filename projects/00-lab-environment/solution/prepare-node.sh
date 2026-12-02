#!/usr/bin/env bash
set -euo pipefail

# Exécuter depuis la console de la VM, après avoir vérifié son nom et son réseau.
# Le compte labadmin provient de l'installation interactive.
if [[ $# != 1 || ${1:-} != control && ${1:-} != web01 && ${1:-} != web02 && ${1:-} != infra01 ]]; then
    printf 'Usage : sudo bash prepare-node.sh control|web01|web02|infra01\n' >&2
    exit 2
fi

node=$1
marker=/etc/ex294-lab-id
expected="ex294-lab:$node"
if [[ $EUID != 0 || $(hostnamectl --static) != "$node" ]]; then
    printf 'Exécutez en root sur la VM nommée %s.\n' "$node" >&2
    exit 1
fi

# Refuser les hôtes hors de la famille et de la version prévue avant toute installation.
source /etc/os-release
case "$ID:${VERSION_ID%%.*}" in
    rhel:10|rocky:10|almalinux:10) ;;
    *) printf 'Système hors du laboratoire : %s %s\n' "$ID" "$VERSION_ID" >&2; exit 1 ;;
esac
if [[ -L $marker || ( -e $marker && ! -f $marker ) ]] ||
    [[ -f $marker && $(<"$marker") != "$expected" ]]; then
    printf 'Marqueur existant incompatible : %s\n' "$marker" >&2
    exit 1
fi
if [[ $(getenforce) != Enforcing || $(id -u labadmin) == 0 ]] || ! id -nG labadmin | grep -qw wheel; then
    printf 'SELinux enforcing et un compte labadmin non-root dans wheel sont requis.\n' >&2
    exit 1
fi

# L'opérateur prépare Python pour les tests et laisse le compte automation à l'apprenant.
dnf -y install python3 python3-dnf python3-libselinux openssh-server sudo man-db man-pages /usr/bin/info /usr/bin/curl
if [[ $node == control ]]; then
    dnf -y install git python3-pip openssh-clients
fi
systemctl enable --now sshd

# Le marqueur lisible par l'apprenant permet le garde-fou sans élévation.
if [[ ! -e $marker ]]; then
    (umask 022; set -o noclobber; printf '%s\n' "$expected" > "$marker")
fi
printf 'VM prête : %s\n' "$expected"
