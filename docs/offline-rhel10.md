# Constituer le dépôt RPM RHEL 10 du laboratoire

**BLOCKED** pour la validation complète. Cette procédure demande un RHEL 10 enregistré, des dépôts approuvés et un clone RHEL 10 jetable correspondant à la cible. Relevez l’architecture, la version mineure, les dépôts autorisés et le profil d’installation de chaque cible. Le contenu soumis à abonnement reste sur un support privé et autorisé. Le dépôt GitHub garde les instructions et l’inventaire.

| Périmètre | Exemples et emplacements |
| --- | --- |
| Relever dans l’installation de base | `python3`, `python3-dnf`, `rpm`, `dnf`, `systemd`, `sudo`, `openssh-server`, `NetworkManager`, `iproute` et `util-linux`. Leur présence dépend du profil. |
| Planifier le déploiement | Apache et son client HTTP, firewalld et ses bindings, SELinux et ses outils Python, LVM, XFS et ext4, NFS et autofs, Chrony, iputils, outils d’archives et planification, `tree`, `jq` et `lsof`. |
| Préparation sur le contrôleur | Git, client SSH, outils de documentation, Python compatible avec le bundle et outils pour générer et vérifier le dépôt (`dnf-plugins-core`, `createrepo_c`, `gnupg2`). Vérifiez la disponibilité de `rhel-system-roles` auprès de vos dépôts approuvés. |

### Résoudre sur la plateforme cible

1. Sur une installation neuve correspondant à la VM cible, relevez `cat /etc/redhat-release`, `rpm --eval '%{_arch}'` et `rpm -qa --qf '%{NAME}-%{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n' | sort`. Conservez ces résultats avec le bundle RPM. Utilisez `rpm -q` pour répartir les paquets directs entre le profil installé et les ajouts nécessaires.
2. Sur un RHEL 10 de préparation, utilisez la même architecture et la même version mineure. Listez les dépôts permis avec `dnf repolist --enabled`. Retenez un instantané approuvé des métadonnées et les dépôts réellement nécessaires, généralement BaseOS et AppStream. Pour l’exercice 11, consignez la version exacte de `tree` disponible. Si l’abonnement fournit les rôles système, ajoutez `rhel-system-roles` et relevez sa version. [Gestion de contenu RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_software_with_the_dnf_tool/searching-for-rhel-content)
3. Créez un répertoire privé neuf. Adaptez `repoids`, `release` et le chemin de destination. Les options limitent la transaction aux dépôts approuvés. `--resolve --alldeps` inclut aussi les dépendances fortes déjà présentes sur le poste de préparation. Vérifiez le plan sur le profil exact de la VM, en particulier les dépendances faibles et les paquets installés d’un instantané différent. Ajoutez explicitement les dépendances faibles requises par un scénario, par exemple un outil de documentation. [Plugin DNF download](https://dnf-plugins-core.readthedocs.io/en/latest/download.html)

```bash
set -euo pipefail
rpm_bundle=/chemin/prive/ex294-rhel10
release=10                    # Remplacer par la release verrouillée du laboratoire.
arch=$(rpm --eval '%{_arch}')
repoids=("rhel-10-for-$arch-baseos-rpms" "rhel-10-for-$arch-appstream-rpms")
mapfile -t packages < <(grep -Ev '^($|#)' scripts/offline-rhel10-packages.txt)
# Ajouter rhel-system-roles à packages si disponible et nécessaire.
options=(--releasever="$release" --disablerepo='*')
for repoid in "${repoids[@]}"; do options+=(--enablerepo="$repoid"); done
umask 077
mkdir -- "$rpm_bundle"
mkdir -- "$rpm_bundle/packages"
printf '%s\n' "$arch" > "$rpm_bundle/architecture.txt"
printf '%s\n' "$release" > "$rpm_bundle/release.txt"
printf '%s\n' "${repoids[@]}" > "$rpm_bundle/sources.txt"
printf '%s\n' "${packages[@]}" > "$rpm_bundle/requested.txt"
dnf -q "${options[@]}" download --resolve --alldeps --url "${packages[@]}" > "$rpm_bundle/origins.txt"
dnf "${options[@]}" download --resolve --alldeps --destdir "$rpm_bundle/packages" "${packages[@]}"
```

### Vérifier les signatures et enregistrer le contenu

Vérifiez les clés RPM sur la page de Red Hat et confirmez que leurs empreintes sont celles autorisées pour votre version. La clé de publication 2 a l’empreinte `567E347AD0044ADE55BA8A5F199E2F91FD431D51`. Red Hat documente également la clé de publication 4 pour RHEL 10.1 et versions ultérieures avec l’empreinte `FCD355B305707A62DA143AB6E422397E50FE8467A2A95343D246D6276AFEDF8F`. Relevez les empreintes des seules clés approuvées, par exemple avec `gpg --show-keys --with-fingerprint /etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release` sur la distribution appropriée. Identifiez la clé de votre laboratoire destinée à signer `repomd.xml` et consignez son empreinte séparément. [Clés de publication Red Hat](https://access.redhat.com/security/team/key)

Vérifiez avec `rpmkeys --checksig --verbose` dans une base RPM temporaire contenant uniquement les clés RPM approuvées. Contrôlez une signature valide pour chaque fichier, ainsi que l’architecture du paquet. Le manifeste ci-dessous exige qu’un RPM ait une seule URL source attendue. Si votre miroir renvoie plusieurs URL, sélectionnez et consignez le miroir réellement utilisé avant de produire le manifeste. Placez les clés publiques approuvées dans le bundle via un canal authentifié.

```bash
# RPM_KEYS pointe sur un fichier contenant les clés RPM publiques approuvées.
# REPO_SIGNER contient l’empreinte du signataire des métadonnées.
: "${RPM_KEYS:?Clés RPM publiques approuvées requises}"
: "${REPO_SIGNER:?Empreinte du signataire du dépôt requise}"
checkdb=$(mktemp -d)
trap 'rm -rf -- "$checkdb"' EXIT
rpmkeys --dbpath "$checkdb" --import "$RPM_KEYS"
for file in "$rpm_bundle"/packages/*.rpm; do
    result=$(LC_ALL=C rpmkeys --dbpath "$checkdb" --checksig --verbose "$file")
    grep -Ei 'signature.*: OK' <<< "$result"
done
cp -- "$RPM_KEYS" "$rpm_bundle/rpm-keys.asc"
gpg --armor --export "$REPO_SIGNER" > "$rpm_bundle/repo-key.asc"
createrepo_c "$rpm_bundle"
gpg --local-user "$REPO_SIGNER" --armor --detach-sign "$rpm_bundle/repodata/repomd.xml"
python3 - "$rpm_bundle" <<'PY'
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import unquote, urlsplit

root = Path(sys.argv[1])
architecture = (root / "architecture.txt").read_text().strip()
origins = {}
for url in (root / "origins.txt").read_text().splitlines():
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise SystemExit(f"Source RPM HTTPS attendue : {url}")
    origins.setdefault(Path(unquote(parsed.path)).name, set()).add(url)
resources = []
for file in sorted(p for p in root.rglob("*") if p.is_file()):
    kind, name, version, arch = "metadata", file.name, "1", architecture
    source = "Préparation locale RHEL 10"
    if file.suffix == ".rpm":
        kind = "rpm"
        name, version, arch = subprocess.check_output(
            ["rpm", "-qp", "--qf", "%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE} %{ARCH}", file], text=True
        ).split()
        urls = origins.get(file.name, set())
        if arch not in (architecture, "noarch") or len(urls) != 1:
            raise SystemExit(f"Architecture ou provenance à contrôler : {file}")
        source = next(iter(urls))
    with file.open("rb") as stream:
        sha = hashlib.file_digest(stream, "sha256").hexdigest()
    resources.append(dict(type=kind, name=name, version=version, architecture=arch,
                          source=source, size=file.stat().st_size, sha256=sha,
                          path=file.relative_to(root).as_posix(), redistribution="Laboratoire autorisé"))
data = dict(prepared_at=datetime.now(timezone.utc).isoformat(), architecture=architecture, resources=resources)
(root / "rpm-manifest.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
PY
sha256sum "$rpm_bundle/rpm-manifest.json"
```

Le relevé des RPM reste privé, y compris les URL et les informations d’abonnement. Gardez les RPM signés à l’identique. La signature des métadonnées locales lie les index au signataire du laboratoire. Comparez au moment du transfert le SHA-256 du manifeste à sa référence authentifiée, puis les tailles et empreintes de **tous** ses chemins relatifs. Vérifiez les empreintes des deux trousseaux avant de les utiliser. [Création et signature de dépôts dans la documentation RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/pdf/composing_a_customized_rhel_system_image/Red_Hat_Enterprise_Linux-10-Composing_a_customized_RHEL_system_image-en-US.pdf)

### Installer dans une VM jetable

Vérifiez que la version et l’architecture de la VM correspondent au relevé. Gardez le réseau externe coupé et un instantané du profil de base. Utilisez une configuration de dépôt **pour la commande uniquement**. Approuvez les empreintes affichées lors de l’import des clés, puis confirmez la transaction après lecture du plan.

```bash
set -euo pipefail
rpm_bundle=/chemin/absolu/vers/le/depot-transfere
reference=REMPLACER_PAR_LE_SHA256_RECU
python3 - "$rpm_bundle" "$reference" <<'PY'
import hashlib
import json
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve(strict=True)
manifest = root / "rpm-manifest.json"
data = manifest.read_bytes()
if hashlib.sha256(data).hexdigest() != sys.argv[2]:
    raise SystemExit("Empreinte du manifeste RPM incorrecte.")
for entry in json.loads(data)["resources"]:
    file = root / entry["path"]
    if not file.is_file() or file.resolve() != file or not file.is_relative_to(root):
        raise SystemExit(f"Ressource RPM absente ou chemin refusé : {file}")
    with file.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if file.stat().st_size != entry["size"] or digest != entry["sha256"]:
        raise SystemExit(f"Empreinte ou taille RPM incorrecte : {file}")
PY
test "$(rpm --eval '%{_arch}')" = "$(cat "$rpm_bundle/architecture.txt")" || exit 2
mapfile -t packages < "$rpm_bundle/requested.txt"
repo_url=$(python3 -c 'from pathlib import Path; import sys; print(Path(sys.argv[1]).as_uri())' "$rpm_bundle")
sudo dnf --noplugins --disablerepo='*' \
    --repofrompath="ex294-offline,$repo_url" --enablerepo=ex294-offline \
    --setopt=ex294-offline.gpgcheck=1 --setopt=ex294-offline.repo_gpgcheck=1 \
    --setopt="ex294-offline.gpgkey=$repo_url/rpm-keys.asc $repo_url/repo-key.asc" \
    install "${packages[@]}"
rpm -q "${packages[@]}"
```

Sur l’instantané jetable, recommencez avec un cache DNF neuf et le réseau externe coupé. Contrôlez le plan résolu, les versions listées par `rpm -q` et un rejeu sans transaction supplémentaire. Faites ensuite les vérifications des projets avec le garde de laboratoire actif. Comparez au moins Apache, firewalld, SELinux en enforcing, le LVM dédié, les exports NFS, autofs et Chrony. Pour le projet 11, pointez les variables du scénario vers ce dépôt signé et sa version de paquet. Pour le projet 20, ouvrez le README du RPM installé et vérifiez les rôles sur la VM. Consignez ces résultats dans le [journal de validation](validation.md).
