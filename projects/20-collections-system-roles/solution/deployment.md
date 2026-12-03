# Correction · Installer un rôle autonome et exercer deux RHEL System Roles

Le [rôle autonome](content/external/ex294_local_notice) contient des defaults, des tâches et les métadonnées Galaxy. L’archive est installée par le requirements de travail qui fixe la source locale. `ANSIBLE_ROLES_PATH` met ce chemin à disposition du contrôleur pour l’appel. Le module du rôle écrit le texte sur la cible locale.

```bash
p=projects/20-collections-system-roles
work=$(mktemp -d)
mkdir -m 0700 "$work/out"
tar -C "$p/solution/content/external" -czf "$work/ex294_local_notice.tar.gz" ex294_local_notice
cat > "$work/requirements.yml" <<EOF
---
roles:
  - name: ex294_local_notice
    src: "$work/ex294_local_notice.tar.gz"
EOF
ansible-galaxy role install -r "$work/requirements.yml" -p "$work/roles"
ansible-galaxy role list -p "$work/roles"
export ANSIBLE_ROLES_PATH="$work/roles"
ansible-playbook -i localhost, "$p/micro-labs/external.yml" -e "ex294_local_notice_dir=$work/out" -e '{"ex294_local_notice_message":"Notice hors ligne"}'
ansible-playbook -i localhost, "$p/micro-labs/external.yml" -e "ex294_local_notice_dir=$work/out" -e '{"ex294_local_notice_message":"Notice hors ligne"}'
printf 'Notice hors ligne\n' | cmp - "$work/out/notice.txt"
unset ANSIBLE_ROLES_PATH
```

Pour la phase RHEL, préparez le RPM depuis un dépôt approuvé sur le contrôleur. Relevez `rpm -q rhel-system-roles` et trouvez les README timesync et selinux avec `rpm -ql rhel-system-roles | grep '/usr/share/doc/'`. Lisez les paramètres de cette version. Le [play](system-roles.yml) sélectionne un FQCN par variante et conserve enforcing. La liste `timesync_ntp_servers` contient un objet avec une adresse et le booléen `iburst`. `selinux_booleans` décrit le booléen, son état et sa persistance. Le [vérificateur](../tests/system-roles.yml) exige la source réellement sélectionnée ou le booléen effectif selon la variante.

```bash
read -r -p 'IPv4 NTP approuvée : ' ntp
ansible-playbook "$p/solution/system-roles.yml" -e p20_l3_variant=time -e "p20_l3_ntp=$ntp"
ansible-playbook "$p/tests/system-roles.yml" -e p20_l3_variant=time -e "p20_l3_ntp=$ntp"
bash scripts/check-convergence.sh --expect-hosts infra01 "$p/solution/system-roles.yml" "$p/tests/system-roles.yml" -e p20_l3_variant=selinux
```

Attendez la sélection de la source avant de retourner au contrôle temps si la convergence chrony est encore en cours. Rejouez avec les mêmes entrées, puis répétez les contrôles après reboot. [Rôle SELinux sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/using_selinux/configuring-selinux-by-using-rhel-system-roles)

[Revenir à l’énoncé](../07-deployment.md)
