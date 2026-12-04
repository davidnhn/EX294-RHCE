# Correction · Examen 03

Le point d’entrée configure le socle, puis reprend l’inspection stricte du disque et l’allocation en taille absolue. La lecture de findmnt protège l’écriture du témoin lorsque le montage manque. Les sondes vérifient indépendamment les couches, grâce aux sorties natives de LVM, NFS, systemd et HTTP.

Appliquez le point d’entrée et évaluez l’état réel avec le correcteur commun.

```bash
ansible-playbook exams/exam-03/solution/site.yml -e p15_confirm=true -e p15_disk=/dev/disk/by-id/LIEN_VERIFIE
python3 exams/grade.py 03
```

Fournissez au correcteur le lien stable du disque réservé dans un fichier de preuve séparé. Contrôlez le montage XFS avant de conclure sur le témoin. Relevez l’export côté serveur en plus des deux lectures côté client.

La commande `grade.py` ci-dessus mesure la phase initiale. La note finale se calcule après convergence, reboot attesté et reconstruction. Suivez le [guide du correcteur](../../../docs/grader.md) et comparez les sous-critères après soumission.
