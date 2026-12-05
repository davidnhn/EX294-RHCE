# Infrastructure autonome · Parc entreprise EX294

Construisez trois nœuds sur le réseau privé du laboratoire. Les deux web servent chacun une page et consomment le même catalogue NFS. Infra01 publie ce catalogue, l’archive et accepte éventuellement le disque de formation réservé à la console.

1. Lire l’[architecture](architecture.md) pour situer les entrées, les rôles et les clients.
2. Construire le parc avec le [parcours en dix étapes](parcours.md), puis refaire l’exercice final depuis un workspace vide.
3. Utiliser l’[atelier des variables](variables.md) pour expliquer le rendu avant toute connexion distante.
4. Consigner les preuves dans le [protocole de validation](validation.md).
5. Retrouver les notions dans la [fiche de synthèse](synthese.md).

## Exporter le projet

Sous Linux ou WSL, choisissez un dossier neuf sur un système de fichiers Linux. Depuis le dépôt de confiance, exportez uniquement la variante entreprise. Conservez une deuxième copie en lecture seule pour les sondes d’état.

```bash
revision=$(git rev-parse HEAD)
workspace="$HOME/lab/Parc entreprise"
trusted="$HOME/lab/Parc entreprise verification"
mkdir -p "$HOME/lab"
mkdir -m 0700 "$workspace" "$trusted"
subtree=projects/24-enterprise-infrastructure/solution/enterprise
git archive "$revision:$subtree" | tar -xf - -C "$workspace"
git archive "$revision:$subtree" | tar -xf - -C "$trusted"
chmod -R a-w "$trusted"
printf '%s\n' "$revision"
```

Le projet exporté contient son inventaire, ses rôles et ses contrôles. Les entrées de séance, archives de dépendances, images et mots de passe viennent séparément de l’opérateur. Les chemins `.local` sont relatifs à la copie. Si le réseau du laboratoire diffère de `192.168.56.0/24`, recoupez les adresses à la console et adaptez la liste d’autorisation de [scope.yml](tasks/scope.yml) dans le projet de confiance avant le déploiement.

## Préparer la séance hors ligne

Utilisez les versions épinglées du parcours. Avant le transfert, contrôlez le bundle avec `scripts/verify-offline.sh` et les instructions du lot 5. Conservez l’empreinte de référence communiquée par l’opérateur. Sur chaque VM, le dépôt file:// doit fournir les paquets et métadonnées signés avec les clés approuvées. Le projet contrôle leurs deux empreintes. Préparez aussi les marqueurs d’identité, la confiance SSH attestée par console, un compte opérateur avec sudo et le trajet privé en zone firewalld `internal`. L’accès SSH administrateur est hérité de ce socle.

```bash
cd -- "$workspace"
unset ANSIBLE_CONFIG ANSIBLE_NAVIGATOR_CONFIG ANSIBLE_COLLECTIONS_PATH ANSIBLE_ROLES_PATH
bash install-content.sh "$bundle/collections" "$bundle/roles/ex294_local_notice.tar.gz"
ansible-galaxy collection list
ansible-galaxy role list -p .local/roles
ansible --version
ansible-inventory --graph
ansible-playbook --list-hosts site.yml
```

Remplissez une **copie externe** de [operator.example.yml](operator.example.yml) avec l’URL, les chemins des clés RPM et des métadonnées et leurs SHA-256 hors bande, puis ajoutez la clé publique Ed25519 de séance. Le mot de passe Vault est fourni séparément depuis un fichier protégé ou par saisie. Placez les fichiers opérateur dans un dossier de séance courant `$inputs` hors workspace. Employez la clé SSH via un agent dédié et conservez `host_key_checking=True`.

```bash
# Vault neuf à chaque séance. prompt demande le mot de passe au contrôleur.
bash prepare-vault.sh "$inputs/vault.yml" enterprise@prompt
ansible-vault view --vault-id enterprise@prompt "$inputs/vault.yml" |
  python3 -c 'import hashlib,sys,yaml; t=yaml.safe_load(sys.stdin)["enterprise_vault_token"]; print("enterprise_expected_token_sha256:", hashlib.sha256((t+"\n").encode()).hexdigest())' \
  > "$inputs/reference.yml"
chmod 0600 "$inputs/reference.yml"
```

Sur le contrôleur RHEL, relevez `rpm -q rhel-system-roles` puis `rpm -ql rhel-system-roles | grep '/usr/share/doc/'`. Ouvrez le README SELinux et confirmez `selinux_state`, `selinux_fcontexts` et `selinux_restore_dirs`. Exécutez `ansible-playbook -i localhost, --syntax-check checks/rhel-role.yml` dans chaque runtime prévu. Le déploiement répète cette résolution côté contrôleur avant les premières modifications distantes. Si le RPM est indisponible, la phase distante RHEL reste **BLOCKED** et les autres exercices locaux restent accessibles. [Documentation Red Hat](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/using_selinux/configuring-selinux-by-using-rhel-system-roles)

## Exécuter avec Core ou Navigator natif

L’exemple suppose que l’accès du projet 03 est prêt et que le venv du parcours est actif. `$lab_user` identifie le compte opérateur, distinct du compte applicatif créé par le rôle.

```bash
ansible-playbook -u "$lab_user" site.yml -e "@$inputs/operator.yml" \
  -e "@$inputs/vault.yml" --vault-id enterprise@prompt
ansible-navigator settings --effective -m stdout
ansible-navigator run site.yml -m stdout --pae false -- -u "$lab_user" \
  -e "@$inputs/operator.yml" -e "@$inputs/vault.yml" --vault-id enterprise@prompt
```

Sur WSL, conservez la copie sur le système de fichiers Linux. Core refuse de découvrir implicitement une configuration dans un répertoire accessible en écriture à tous. Si votre montage l’impose, vérifiez les droits puis désignez explicitement le fichier avec `ANSIBLE_CONFIG="$PWD/ansible.cfg"`.

## Exécuter avec l’EE existant

Chargez l’image depuis le bundle validé. Vérifiez son identifiant **avec le contrôle du lot 4** `projects/22-navigator-ee/solution/assert-ee-image.sh` depuis la copie du parcours ou avec l’empreinte attestée du bundle. Ajoutez au runtime la collection issue du RPM RHEL, par montage en lecture seule de l’arborescence `ansible_collections/redhat/rhel_system_roles` complète au chemin de collections du conteneur. Le shell de lancement reste dans un dossier vide. Montez les seules entrées de séance, les clés d’hôte attestées et le workspace explicitement. L’agent dédié ne transporte que la clé de séance. Suivez le mode opératoire de montage de l’agent déjà éprouvé pour l’EE du parcours. Sur Podman enforcing, appliquez le relabel aux seules copies temporaires réservées à la séance.

```bash
# cwd : dossier vide de lancement. known_hosts : fichier dédié aux trois VM.
# rpm_collections : dossier parent de ansible_collections fourni par le RPM.
# inputs contient operator.yml, vault.yml et une source vault-pass protégée.
ANSIBLE_NAVIGATOR_CONFIG="$workspace/ansible-navigator.yml" \
  ansible-navigator exec -m stdout --ee true --ce docker \
  --eei localhost/ex294-ee:2.16.15 --pp never \
  --eev "$workspace:/workspace:ro" "$known_hosts:/run/ex294-known_hosts:ro" \
        "$inputs:/run/ex294-inputs:ro" "$rpm_collections:/usr/share/ansible/collections:ro" \
  --senv ANSIBLE_CONFIG=/workspace/ansible.cfg ANSIBLE_HOST_KEY_CHECKING=True \
  'ANSIBLE_SSH_COMMON_ARGS=-o StrictHostKeyChecking=yes -o UserKnownHostsFile=/run/ex294-known_hosts' \
  -- ansible-playbook -u "$lab_user" /workspace/site.yml \
  -e @/run/ex294-inputs/operator.yml -e @/run/ex294-inputs/vault.yml \
  --vault-id enterprise@/run/ex294-inputs/vault-pass
```

Commencez dans l’EE par `ansible --version`, `ansible-inventory --graph`, la liste des collections puis un ping sur `managed`, en gardant exactement les mêmes montages et réglages. Vérifiez le réseau du conteneur et le droit de lecture des entrées par l’identité du conteneur. Les copies privées de séance doivent appartenir à cette identité. Le refus d’une clé d’hôte inconnue doit être observé avec un fichier séparé. Le rôle SELinux doit être visible **dans** le runtime de contrôle.

## Dev Container

Ouvrez le dossier exporté et utilisez **Reopen in Container** avec l’image attestée déjà chargée. La [configuration](.devcontainer/devcontainer.json) reprend le Dev Container du parcours. Depuis le terminal intégré, relevez `pwd`, `ansible --version` et `ansible-inventory --graph`, puis exercez `variables.yml`. Pour une exécution distante, attestez les mêmes ressources SSH et RPM que dans l’EE avant le ping. La preuve d’ouverture dans VS Code s’observe dans son interface.
