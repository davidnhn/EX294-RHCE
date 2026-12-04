# Correction · Examen 04

Le catalogue et le portail utilisent deux mécanismes de réutilisation. La correction charge la valeur source par Vault et vérifie l’empreinte sur la destination. Le contenu rendu et le secret sont testés via leurs interfaces de consommation et les valeurs attendues de la séance.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-04/solution/site.yml --vault-id train@prompt -e "p21_vault_file=$PWD/.lab/exam04-vault.yml"
python3 exams/grade.py 04 --proof .lab/exam04-proof.json
```

Le correcteur reçoit uniquement la preuve privée de l’opérateur. Dans le contrôleur jetable, rejouez le Vault avec le même moyen d’ouverture. Vérifiez la confidentialité même avec le diff demandé, puis examinez séparément le vhost et l’unité.

La commande `grade.py` ci-dessus mesure la phase initiale. La note finale se calcule après convergence, reboot attesté et reconstruction. Suivez le [guide du correcteur](../../../docs/grader.md) et comparez les sous-critères après soumission.
