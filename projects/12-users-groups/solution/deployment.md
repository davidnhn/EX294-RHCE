# Correction · Gérer des comptes ciblés et leur cycle de vie

Depuis la racine, préparez `install -d -m 0700 .lab/12-l3`. Générez une seule fois un hash de mot de passe de formation avec `openssl passwd -6`, puis créez `.lab/12-l3/accounts.vault.yml` avec `ansible-vault create --vault-id users@prompt .lab/12-l3/accounts.vault.yml`. Dans l’éditeur, placez le hash de formation sous la clé `hashes.ex294l3editor`, soit une entrée `ex294l3editor` indentée sous `hashes:`. Le hash reste stable au rejeu. Le corrigé lit la clé publique `~/.ssh/ex294_automation.pub`. Pour une autre clé approuvée, transmettez son chemin public dans `p12_l3_public_key` aux deux plays.

```bash
p=projects/12-users-groups
bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 "$p/solution/deployment.yml" "$p/tests/deployment.yml" --vault-id users@prompt
bash scripts/check-convergence.sh --expect-hosts web01,web02,infra01 "$p/solution/deployment.yml" "$p/tests/deployment.yml" --vault-id users@prompt -e '{"p12_l3_retire":true}'
```

Dans le [corrigé](deployment.yml), `selectattr('scope', 'in', group_names)` conserve des dictionnaires de comptes. Sur web, l’éditeur et le temporaire passent cette sélection. La condition de retrait écarte le temporaire de la création et le module `user` le retire sans supprimer ses fichiers. Le garde et la lecture NSS vérifient les noms et numéros avant modification. Le contrôleur déchiffre le hash, les tâches `no_log` protègent ses résultats et la VM applique le compte et valide sudoers.

Le [play de sélection](../micro-labs/accounts.yml) vérifie les mêmes listes à partir de l’inventaire sans appeler les modules système. Depuis la racine, jouez `ansible-playbook -i inventories/lab/hosts.yml projects/12-users-groups/micro-labs/accounts.yml`, puis ajoutez `-e '{"p12_l3_retire":true}'`. Web conserve un seul compte actif dans le second passage et infra01 conserve le même profil.

Le [vérificateur](../tests/deployment.yml) mesure NSS, les groupes effectifs de tous les comptes actifs, le mode et la clé. Les tâches qui lisent Vault et shadow, puis comparent exactement les deux hashes, utilisent `no_log`. Gardez `ANSIBLE_DEBUG` désactivé et laissez les valeurs dans Vault. Depuis la console, `sudo chage -l ex294l3editor` distingue les deux expirations. La délégation exécute `id -u` et la politique doit refuser `id -un` et `true`.

Après un déploiement normal, lancez `ansible-playbook "$p/tests/preserve-membership.yml" --limit web01 --vault-id users@prompt`. Le scénario ajoute un groupe secondaire hors du profil et exige sa présence avec `ex294l3share` après le rejeu. Comparez `id -Gn ex294l3editor` avant et après. En mode retrait, `getent passwd ex294l3temp` doit échouer sur le web, tandis que le vérificateur exige son home et l’UID 27423. Un passage en mode normal réintroduit le compte temporaire. Rejouez le vérificateur après le redémarrage du laboratoire.

[Revenir à l’énoncé](../07-deployment.md)
