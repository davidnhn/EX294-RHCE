# Incidents d’un premier déploiement

| Symptôme | Étape de diagnostic | Correction |
| --- | --- | --- |
| `couldn't resolve module/action` | Exécuter un syntax-check sur `broken-examples/missing-module.yml`, puis chercher avec `ansible-doc -l` | Retrouver l’orthographe et le FQCN exact |
| `did not find expected key` | Aligner les clés de même niveau et vérifier les chaînes qui débutent par Jinja2 | Réparer le document avant de relancer |
| DNF ne charge pas ses bindings | Sur la VM, essayer `/usr/bin/python3 -c 'import dnf'` et vérifier l’interpréteur d’inventaire | Installer la dépendance système du projet 00 et utiliser son Python |
| Page différente après déploiement | Comparer la réponse HTTP, le contenu du fichier et le DocumentRoot effectif | Vérifier le vhost actif et le fichier ciblé |
| Service accessible, mais redémarrage en échec | Examiner `systemctl is-enabled httpd`, puis le journal du dernier boot | Corriger l’activation ou l’erreur d’unité et relancer le contrôle |
| Second passage avec changements | Identifier la tâche `changed` et lire ses paramètres | Assurer l’état souhaité avec `present` ou `started` lorsque ces états conviennent |
