# Correction et révision

## Construction S

Créez un play `hosts: localhost`, `connection: local`, `gather_facts: false`. Un `ansible.builtin.debug` affiche `inventory_hostname`, `ansible_version.full` et `ansible_playbook_python`. Un `assert` exige `ansible_version.major == 2` et `ansible_version.minor == 16`. Comparez avec `ansible-navigator settings --effective -m stdout` et `ansible-navigator run site.yml -i localhost, -m stdout`. Dans l’EE identifié par le TP, relevez aussi `ansible-navigator images` et `collections`, puis comparez au [vérificateur](../tests/verify.yml).

[Revenir aux exercices](../03-independent-exercises.md)

## Réponses de révision

1. Celui du runtime natif effectivement lancé, ici le venv du parcours.
2. Dans le conteneur qui héberge Core.
3. Lancer `ansible-navigator doc` avec la même configuration et le même runtime que le run.
4. Le tag peut changer et le digest identifie le contenu de l’image.
5. Il ne mesure ni les chemins de l’image, ni les montages d’agent et de confiance requis dans ce runtime.

[Revenir à la fiche](../06-cheatsheet.md)
