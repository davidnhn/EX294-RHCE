# Correction · Examen 05

Diagnostiquez chaque couche séparément. Comparez alors `curl` local et distant, `matchpathcon`, les zones effectives, le résultat de getent, fstab et les montages. Une fois la panne localisée, réappliquez l’état souhaité. La correction assemble les modules guidés afin de rendre les réparations rejouables, y compris si plusieurs dérives coexistent.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-05/solution/site.yml
python3 exams/grade.py 05
```

Le rejeu part du snapshot dégradé et conserve le diagnostic. Confirmez le port et la racine servis, l’export côté serveur, la délégation restrictive et la valeur sysctl après un véritable redémarrage.

La commande `grade.py` ci-dessus mesure la phase initiale. La note finale se calcule après convergence, reboot attesté et reconstruction. Suivez le [guide du correcteur](../../../docs/grader.md) et comparez les sous-critères après soumission.
