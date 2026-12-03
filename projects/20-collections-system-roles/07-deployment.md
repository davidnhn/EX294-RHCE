# Déploiement D · Installer un rôle autonome et exercer deux RHEL System Roles

**Durée conseillée** — 40 min pour les deux volets.

## Situation et prérequis

L’équipe remet une archive de rôle hors ligne. Construisez votre appel depuis un play vide et un répertoire temporaire. Pour la seconde partie, préparez `infra01` et un contrôleur RHEL avec le RPM `rhel-system-roles` et les guides de sa version.

## Entrées

Archive locale du rôle `ex294_local_notice`, `requirements.yml`, profil `Notice hors ligne` et un dossier temporaire privé. Sur RHEL, utilisez une adresse IPv4 de temps approuvée et le mode SELinux enforcing existant.

## Résultats à démontrer

Prouvez le rôle installé au chemin isolé, le contenu de la notice et le rejeu sans changement. Sur RHEL, lancez séparément les variantes timesync et SELinux, mesurez la version du RPM, la source choisie, `Enforcing` et le booléen prévu après reboot.

## Documentation hors ligne

`ansible-galaxy role install --help`, `ansible-galaxy role list --help`, `ansible-doc ansible.builtin.include_role`, `rpm -ql rhel-system-roles` et les README livrés par le RPM.

## Indices progressifs

- L’archive et les paramètres appartiennent à deux étapes différentes.
- Vérifiez le rôle temps à travers chrony et le rôle de sécurité à travers la politique effective.

[Correction séparée](solution/deployment.md)
