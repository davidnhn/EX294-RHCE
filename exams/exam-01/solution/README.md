# Correction · Examen 01

Le premier play fixe les données communes à partir des variables magiques. Le second scope le lanceur et Apache aux hôtes web. Le troisième rend le groupe du catalogue à partir de l’inventaire. Le template trie les alias pour éviter un changement causé par leur ordre de chargement.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-01/solution/site.yml
python3 exams/grade.py 01
```

Démontrer aussi le lancement du même point d’entrée avec Navigator et la provenance du paquet. Sur une copie jetable, variez un groupe de l’inventaire et vérifiez que le catalogue reflète cette variation.

La commande `grade.py` ci-dessus mesure la phase initiale. La note finale se calcule après convergence, reboot attesté et reconstruction. Suivez le [guide du correcteur](../../../docs/grader.md) et comparez les sous-critères après soumission.
