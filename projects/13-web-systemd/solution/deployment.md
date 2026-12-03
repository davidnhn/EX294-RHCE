# Correction · Déployer deux profils web et leurs sondes

Le [corrigé exécutable](site.yml) distribue les deux modèles selon [les paramètres du déploiement](vars/deployment.yml). Le contrôleur résout `inventory_hostname` et choisit un nom. Il rend le site et l’unité. `template.validate` contrôle les candidats sur l’hôte. Après changements, les handlers rechargent Apache et mettent à jour la sonde systemd dans l’ordre du play.

```bash
p=projects/13-web-systemd
bash scripts/check-convergence.sh --expect-hosts web01,web02 "$p/solution/site.yml" "$p/tests/verify.yml" -e "@$p/solution/vars/deployment.yml"
```

Sur la console de `web01`, utilisez `curl -fsS -H 'Host: atelier.ex294.test' http://127.0.0.1/`. Sur `web02`, utilisez l’en-tête `inventaire.ex294.test`. Le texte comporte respectivement `Projet 13 web01` et `Projet 13 web02`. `systemctl show ex294-http-check.service -p ActiveState -p SubState -p Result` doit indiquer `active`, `exited` et `success` dans l’ordre donné par systemd. Vérifiez à nouveau après le redémarrage du laboratoire. Pour une transition, modifiez le nom dans une copie du fichier d’entrées et rejouez avec la même copie pour la validation.

## Diagnostiquer un nom de vhost incorrect

Sur `web01`, répétez la lecture avec un nom absent de `httpd -S`. Ici, Apache utilise le premier vhost pour la même adresse et le même port. Avec la page du projet 04 déjà déployée, ce vhost peut répondre `200` avec son propre document. Ce statut prouve que le serveur a traité la requête. L’identité du site se prouve par la combinaison du nom demandé, de la table des vhosts et du marqueur du document.

```bash
sudo httpd -S
curl -sS -i -H 'Host: absent-vhost.ex294.test' http://127.0.0.1/
curl -sS -i -H 'Host: atelier.ex294.test' http://127.0.0.1/
```

Cherchez `Projet 13 web01` dans la deuxième réponse. Si le premier document manque, son statut peut être `403` ou `404`. Comparez alors les racines indiquées par la configuration et le contenu du document sélectionné.

[Revenir à l’énoncé](../07-deployment.md)
