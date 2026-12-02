#!/usr/bin/env bash
set -euo pipefail

[[ $(cat /etc/ex294-lab-id) == ex294-lab:infra01 ]]
work=${1:-"$HOME/ex294-rhcsa"}
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
# Par défaut, on teste le script de l'apprenant dans son répertoire de travail.
report=${2:-"$work/report.sh"}
failures=0

check() {
    local name=$1
    shift
    if "$@"; then
        printf 'OK  %s\n' "$name"
    else
        printf 'KO  %s\n' "$name" >&2
        failures=$((failures + 1))
    fi
}

check_files() {
    [[ $(stat -c '%a' "$work/services.txt") == 640 &&
        $(readlink "$work/services.link") == services.txt &&
        $work/services.txt -ef $work/services.hard &&
        $(cat "$work/active.txt") == 'sshd active' &&
        -s $work/errors.log ]] || return 1
    tar -xOzf "$work/services.tar.gz" services.txt | cmp - "$work/services.txt" || return 1
    tar -xOjf "$work/services.tar.bz2" services.txt | cmp - "$work/services.txt"
}

check_report() {
    bash "$script_dir/check-report.sh" "$report" "$work/services.txt"
}

check_storage() {
    [[ $(findmnt -rn -o FSTYPE --mountpoint /srv/ex294-data) == xfs &&
        $(findmnt -sn -o SOURCE --mountpoint /srv/ex294-data) == UUID=* ]] || return 1
    sudo lvs --noheadings -o lv_name vg_exam >/dev/null
}

check_accounts() {
    getent passwd examops >/dev/null &&
        id -nG examops | grep -qw ex294ops &&
        [[ $(sudo getent shadow examops | cut -d: -f5) == 30 ]] &&
        sudo -l -U examops | grep -q '/usr/bin/id'
}

check_journal() {
    sudo journalctl -q -b -1 -t ex294-assessment -o cat | grep -Fx ex294-persistent >/dev/null
}

check 'A · fichiers, liens, filtrage et archives' check_files
check 'C · script et traitement des entrées' check_report
check 'D · journal conservé après reboot' check_journal
check 'E · état LVM, XFS et configuration fstab' check_storage
check 'F · cible par défaut' test "$(systemctl get-default)" = multi-user.target
check 'H · identité, expiration et privilège' check_accounts
check 'I · SELinux revenu à enforcing' test "$(getenforce)" = Enforcing
printf '%d groupe(s) en échec. Complétez les contrôles manuels des stations.\n' "$failures"
(( failures == 0 ))
