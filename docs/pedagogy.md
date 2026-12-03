# Modèle de cours Ansible

Les projets [04](../projects/04-yaml-first-playbooks/README.md), [05](../projects/05-variables-facts/README.md) et [06](../projects/06-loops-conditionals/README.md) forment une progression. On observe d’abord un fichier qui converge, puis la provenance des données et enfin la sélection répétée par hôte et par élément.

| Étape | Travail de l’apprenant |
| --- | --- |
| 1. Comprendre la notion | Identifier le problème, les entrées, les types, la cible et l’état souhaité. |
| 2. Prédire le résultat | Écrire les valeurs et cibles attendues, y compris les tâches omises. |
| 3. Exécuter un exemple commenté | Suivre le rendu sur le contrôleur, l’action sur la cible et le retour du module. |
| 4. Modifier l’exemple | Changer une entrée à la fois et expliquer l’écart avec la prédiction. |
| 5. Construire depuis un fichier vide | Partir du résultat attendu, choisir les outils avec l’aide locale et conserver les preuves. |
| 6. Diagnostiquer une erreur | Localiser l’étape en défaut à partir d’un type, d’un code retour ou d’un état lu. |
| 7. Vérifier l’état réel et l’idempotence | Faire une lecture indépendante et rejouer à entrées et cibles constantes. |
| 8. Réviser sans consulter la solution | Expliquer et reconstruire de mémoire, puis comparer aux réponses séparées. |

| Page | Contenu et preuve attendus |
| --- | --- |
| `01-theory.md` | Partir d’un besoin concret. Montrer la syntaxe minimale, les rôles des mots-clés et une sortie. Pour chaque expression composée, noter l’entrée, les formes intermédiaires et la valeur finale. Relier une erreur fréquente à sa cause et donner la commande de documentation hors ligne. |
| `02-guided-lab.md` | Faire prédire un type, une cible ou un changement, puis exécuter le micro-TP et comparer la sortie à la prédiction. Ajouter ensuite une seule difficulté à la fois. Terminer sur un état à observer par une lecture indépendante. |
| `03-independent-exercises.md` | Donner une tâche à refaire seul et une preuve mesurable. La construction autonome part d’un fichier vide ou, pour une station d’infrastructure, d’une fiche d’observations vide. Les indices viennent après le résultat attendu. |
| `06-cheatsheet.md` | Réunir les commandes de recherche hors ligne, les pièges et les questions de compréhension active. |
| `solution/revision.md` | Séparer la correction de construction et les réponses aux questions. |

Dans les exemples, expliciter qui lit ou rend les données, où le module agit et quand apparaît une variable. Une tâche idempotente se démontre en observant l’état puis en répétant la même demande. Inclure un cas qui révèle une erreur ou une limite, comme le booléen transmis en texte ou la connexion réussie suivie d’une condition d’attente fausse.

Les micro-TP de référence s’exécutent sous Linux ou WSL sur l’inventaire local fourni, sans élévation. Les TP d’intégration utilisent les VM, l’inventaire et les gardes du laboratoire. Le [journal](validation.md) attribue chaque preuve à son environnement.

**HIGH** correspond à une compétence à reproduire seul. **MEDIUM** indique un usage autonome avec l’aide locale. **LOW** signale un approfondissement du parcours. Les niveaux suivent la [matrice des objectifs](../EXAM-OBJECTIVES.md) et expriment une priorité d’apprentissage. [Objectifs publics EX294](https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux)
