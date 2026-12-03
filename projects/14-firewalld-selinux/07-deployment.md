# Déploiement D · Publier un service et prouver le refus sur l’autre nœud

**Durée conseillée** — 45 min.

## Situation et prérequis

Les deux serveurs web écoutent sur le réseau de laboratoire. L’accès depuis `control` doit réussir vers `web01` et être refusé vers `web02`. Gardez l’accès à la console pendant la séance et SELinux enforcing. Construisez votre play depuis un fichier vide.

## Entrées

Port dédié TCP `18094`, zone privée `internal`, type `http_port_t`, contenu sous `/srv/ex294-14` et contexte `httpd_sys_content_t`. La politique réseau diffère selon l’alias. Le service doit être actif sur les deux VM.

## Résultats à démontrer

Sur les deux, démontrez l’écoute en boucle locale et les étiquettes. Prouvez l’autorisation en mémoire et au boot sur web01, l’absence du port dans les deux politiques de web02 et le résultat correspondant depuis control. Rejouez avec les mêmes données puis confirmez après reboot.

## Documentation hors ligne

`ansible-doc ansible.posix.firewalld community.general.seport community.general.sefcontext`, `man firewall-cmd`, `man semanage-port` et `man restorecon`.

## Indices progressifs

- Une panne en boucle locale invalide l’interprétation du refus réseau.
- Vérifiez la zone de l’interface privée. Une règle de port présente uniquement en permanent ne démontre pas l’accès courant.

[Correction séparée](solution/deployment.md)
