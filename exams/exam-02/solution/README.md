# Correction · Examen 02

Les modes du dossier gèrent l’héritage du groupe. Le site et les règles de zone sont dans des plays séparés pour tester chacun indépendamment. Le jeu de données est préparé avant l’import du projet de sauvegarde, qui préserve les données existantes et construit une archive déterministe.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-02/solution/site.yml
python3 exams/grade.py 02
```

Utilisez un deuxième passage et comparez changed. Vérifiez le score après redémarrage, puis à nouveau après reconstruction à partir du snapshot de départ.
