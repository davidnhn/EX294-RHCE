# Examens blancs EX294

Les cinq sujets sont des créations pédagogiques fondées sur les objectifs publics. Chaque sujet comporte un barème de 300 points et une correction indépendante par état observable. La note sert au suivi du parcours.

| Sujet | Durée | Scénario | Correction |
| --- | ---: | --- | --- |
| [01](exam-01/README.md) | 90 min | Fondamentaux et inventaire d’un atelier | [Corrigé](exam-01/solution/README.md) |
| [02](exam-02/README.md) | 150 min | Comptes, web et exploitation Linux | [Corrigé](exam-02/solution/README.md) |
| [03](exam-03/README.md) | 240 min | Infrastructure de médiathèque avec stockage et NFS | [Corrigé](exam-03/solution/README.md) |
| [04](exam-04/README.md) | 240 min | Portail d’assistance, rôle et secret Vault | [Corrigé](exam-04/solution/README.md) |
| [05](exam-05/README.md) | 240 min | Réparer des incidents dans un parc installé | [Corrigé](exam-05/solution/README.md) |

## Séance et correction

Partez de 03-ready ou du point indiqué par le sujet. Préparez les ressources locales avant de retirer l’accès externe. Gardez une copie du travail sur control et lisez seulement l’énoncé et les critères pendant la séance.

Lancez les contrôles sur les VM privées dont l’identité a été préparée au projet 00. Le correcteur interroge chaque alias par SSH, utilise sudo uniquement pour les sondes qui en ont besoin et applique les critères à leurs résultats. Chaque critère obtient ses points lorsque toutes les sondes et cibles réussissent. Une cible absente ou inaccessible fait échouer ses sondes. Le rapport liste les tests par compétence, alias et cause, sans reproduire les sorties des sondes. Le nom de la tâche du candidat et le choix de module restent libres.

```bash
python3 exams/grade.py 01
python3 exams/grade.py 02 --inventory inventories/lab/hosts.yml --report .lab/exam-02-result.json
python3 exams/grade.py 04 --proof .lab/exam04-proof.json
```

Le contrôleur utilise Python 3.12 et Ansible Core. Le code de sortie vaut 0 pour un score complet, 1 pour un score inférieur et 2 en cas d’erreur de collecte ou de configuration. Le fichier du rapport est facultatif. Créez son dossier parent au préalable.

Pour démontrer le rejeu, notez d’abord l’état rendu, redémarrez les nœuds et regradez. Restaurez le point initial, exécutez les playbooks du candidat depuis control puis regradez. Pour l’examen 05, réappliquez la préparation avant le rejeu. Conservez les trois rapports. Un score produit uniquement sur un parc corrigé manuellement laisse la reconstruction à vérifier.

[Objectifs publics EX294](https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux)
