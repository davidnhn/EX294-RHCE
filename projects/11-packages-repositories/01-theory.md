# Paquets, dépôts et signatures

**Prérequis** — projets 03 et 04, dépôt signé et clé de l’exercice sous `.lab/rpmrepo`.

**Objectifs** — distinguer le paquet disponible du paquet installé et retrouver le dépôt et la version de la transaction.

- **HIGH** — dépôts, signature et état RPM.
- **MEDIUM** — sélection de la version et isolation du dépôt.
- **LOW** — métadonnées d’un miroir de pratique.

## Séparer la source, la signature et la transaction

Sur `infra01`, `dnf --disablerepo='*' --enablerepo=ex294-lab list --available tree` consulte une seule source. `rpm -q tree` consulte la base installée. Une sortie DNF avec un candidat n’implique aucune installation. L’activation d’un dépôt dans sa configuration et la restriction à ce dépôt pour une transaction sont deux décisions distinctes.

`yum_repository` écrit la définition sur la VM, `rpm_key.fingerprint` vérifie la clé avant son import et `dnf` compare la demande à la base RPM. `baseurl: file:///var/tmp/ex294-11-repo` désigne le disque de la VM. `copy.src` désigne en revanche le dépôt assemblé sur le contrôleur. Vérifiez le contrôle de signature par `gpgcheck` et `disable_gpg_check: false`. Un échec de dépendance invite à inspecter la liste des RPM et le dépôt, en conservant la validation des signatures.

Pour construire le nom demandé, `p11_package` vaut `tree` et `p11_package_version` est une chaîne vide par défaut. La condition rend le suffixe `''` et `~` donne `tree`. Si le suffixe vaut `1.0-1.el10` dans un jeu fictif, le résultat devient `tree-1.0-1.el10`. Comparez au NVR réellement présent dans le dépôt.

Le paquet RPM possède un nom, une version et un release. Le dépôt fournit des métadonnées et indique les paquets disponibles. `gpgcheck` valide les signatures des paquets. `repo_gpgcheck` répond à une autre question, celle de la signature des métadonnées. Le dépôt d’exercice conserve les signatures de paquets de la distribution. Pour une gestion de versions, `present` est plus déterministe que `latest`, dont l’effet dépend des versions disponibles.

La clé placée dans le dépôt local est publique. Relevez son empreinte dans une source approuvée et comparez-la à la clé exportée avant installation.

[Gestion des logiciels avec DNF sur RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/managing_software_with_the_dnf_tool/)
