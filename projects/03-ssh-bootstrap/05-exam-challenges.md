# Défi · Rendre des VM administrables en 30 minutes

Repartez de `00-clean`. Configurez la connexion des trois VM et le sudo sur le compte dédié. Vérifiez que le mauvais alias ou une erreur de validation sudoers donne un échec explicite. Exécutez le [contrôle](tests/verify.yml), redémarrez un nœud depuis sa console et contrôlez de nouveau la connexion et l’élévation.

Gardez les clés privées et phrases de passe hors du dépôt. Le barème du défi attribue un tiers à la confiance SSH, un tiers à l’amorçage reproductible et un tiers au contrôle fonctionnel. Prenez `03-ready` une fois les trois VM vérifiées.
