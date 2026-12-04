# Correction · Examen 02

Les modes du dossier gèrent l’héritage du groupe. Le site et les règles de zone sont dans des plays séparés pour tester chacun indépendamment. Le jeu de données est préparé avant l’import du projet de sauvegarde, qui préserve les données existantes et construit une archive déterministe.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-02/solution/site.yml
python3 exams/grade.py 02
```

Séparez l’observation des deux propriétés systemd, la réponse depuis le pair privé et la preuve d’une archive produite au déclenchement du timer. La forme de la commande cron peut varier tout en conservant la périodicité et l’action.

La commande `grade.py` ci-dessus mesure la phase initiale. La note finale se calcule après convergence, reboot attesté et reconstruction. Suivez le [guide du correcteur](../../../docs/grader.md) et comparez les sous-critères après soumission.
