# Correction et révision

## Construction S

Créez `origin=$(mktemp -d)`, `work=$(mktemp -d)`, puis `git init --bare "$origin"` et `git clone "$origin" "$work"`. Dans ce clone, faites `git switch -c practice/empty`. Dans `site.yml`, un play `hosts: localhost` avec `connection: local` et `gather_facts: false` appelle `ansible.builtin.debug: {msg: formation Git}`. Vérifiez avec `ansible-playbook -i localhost, site.yml --syntax-check` puis jouez le play. Indexez avec `git add site.yml`, relisez `git diff --cached`, commitez avec l’identité locale du clone et poussez `git push -u origin practice/empty`. Comparez `git rev-parse HEAD` à `git ls-remote origin refs/heads/practice/empty`. Clonez cette branche ailleurs et rejouez.

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. La version indexée par rapport au commit courant.
2. Le commit et le déplacement de référence demandé. L’édition non commitée reste locale.
3. Le SHA vu avec ls-remote et le contenu du commit dans un second clone.
4. Le terminal et les outils installés dans le conteneur, sauf lancement explicite d’un autre runtime.
5. Utiliser le syntax-check puis un play volontairement local avec un inventaire explicite.

[Revenir à la fiche](../06-cheatsheet.md)
