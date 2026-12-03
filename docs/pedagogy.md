# Modèle de cours Ansible

Les projets [04](../projects/04-yaml-first-playbooks/README.md), [05](../projects/05-variables-facts/README.md) et [06](../projects/06-loops-conditionals/README.md) forment une progression. On observe d’abord un fichier qui converge, puis la provenance des données et enfin la sélection répétée par hôte et par élément.

| Page | Contenu et preuve attendus |
| --- | --- |
| `01-theory.md` | Partir d’un besoin concret. Montrer la syntaxe minimale, les rôles des mots-clés et une sortie. Pour chaque expression composée, noter l’entrée, les formes intermédiaires et la valeur finale. Relier une erreur fréquente à sa cause et donner la commande de documentation hors ligne. |
| `02-guided-lab.md` | Faire prédire un type, une cible ou un changement, puis exécuter le micro-TP et comparer la sortie à la prédiction. Ajouter ensuite une seule difficulté à la fois. Terminer sur un état à observer par une lecture indépendante. |
| `03-independent-exercises.md` | Donner une tâche à refaire seul et une preuve mesurable. Le premier indice oriente la recherche. Le deuxième désigne la structure de données, la condition ou la commande à combiner. |
| `solution/exercices.md` | Fournir le code ou les modifications et expliquer les résultats attendus, avec les commandes de preuve. Garder les corrections à part pour permettre un premier essai autonome. |

Dans les exemples, expliciter qui lit ou rend les données, où le module agit et quand apparaît une variable. Une tâche idempotente se démontre en observant l’état puis en répétant la même demande. Inclure un cas qui révèle une erreur ou une limite, comme le booléen transmis en texte ou la connexion réussie suivie d’une condition d’attente fausse.

Les micro-TP de référence s’exécutent sous Linux ou WSL sur l’inventaire local fourni, sans élévation. Les TP d’intégration utilisent les VM, l’inventaire et les gardes du laboratoire. Le [journal](validation.md) attribue chaque preuve à son environnement.
