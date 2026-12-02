# Correction · Examen 04

Le catalogue et le portail utilisent deux mécanismes de réutilisation. La correction charge la valeur source par Vault et vérifie l’empreinte sur la destination. Le contenu rendu et le secret sont testés via leurs interfaces de consommation et les valeurs attendues de la séance.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-04/solution/site.yml --vault-id train@prompt -e "p21_vault_file=$PWD/.lab/exam04-vault.yml"
python3 exams/grade.py 04 --proof .lab/exam04-proof.json
```

Utilisez un deuxième passage et comparez changed. Vérifiez le score après redémarrage, puis à nouveau après reconstruction à partir du snapshot de départ.
