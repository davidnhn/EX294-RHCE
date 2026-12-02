# Correction · Examen 01

Le premier play fixe les données communes à partir des variables magiques. Le second scope le lanceur et Apache aux hôtes web. Le troisième rend le groupe du catalogue à partir de l’inventaire. Le template trie les alias pour éviter un changement causé par leur ordre de chargement.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-01/solution/site.yml
python3 exams/grade.py 01
```

Utilisez un deuxième passage et comparez changed. Vérifiez le score après redémarrage, puis à nouveau après reconstruction à partir du snapshot de départ.
