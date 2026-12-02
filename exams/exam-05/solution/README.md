# Correction · Examen 05

Diagnostiquez chaque couche séparément. Comparez alors `curl` local et distant, `matchpathcon`, les zones effectives, le résultat de getent, fstab et les montages. Une fois la panne localisée, réappliquez l’état souhaité. La correction assemble les modules guidés afin de rendre les réparations rejouables, y compris si plusieurs dérives coexistent.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-05/solution/site.yml
python3 exams/grade.py 05
```

Utilisez un deuxième passage et comparez changed. Vérifiez le score après redémarrage, puis à nouveau après reconstruction à partir du snapshot de départ.
