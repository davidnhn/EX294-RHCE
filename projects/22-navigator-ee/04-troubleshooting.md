# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Navigator tente de télécharger en plein exercice | Lire la politique effective et podman image list | Précharger l’image et configurer la politique never |
| Un FQCN existe en natif uniquement | Comparer les listes de collections et les versions dans l’image | Reconstruire l’image avec le manifeste attendu |
| Le play d’observation marche mais SSH échoue | Vérifier l’agent, known_hosts et le réseau du conteneur | Exposer les bons chemins et préserver le contrôle de clé d’hôte |
