# Exercices autonomes

## E1 · UID et groupes

Ajoutez un groupe secondaire à un compte d’essai, rejouez votre play et confirmez que ce groupe reste présent avec `append`.

## E2 · Hash et rotation

Générez un hash SHA-512 de laboratoire avec `openssl passwd -6` en interactif. Chiffrez-le avec `ansible-vault encrypt_string --name p12_password_hash` via stdin. Faites une rotation, puis comparez l’ancienne et la nouvelle possibilité de connexion.

## E3 · Délégation ciblée

Depuis le compte d’exercice, comparez le résultat de `sudo -n /usr/bin/id -u` et d’une autre commande sans privilèges. Contrôlez séparément la liste des droits sudo.

Recherche hors ligne. Consultez `ansible-doc -s ansible.builtin.user`, `ansible-doc -s ansible.posix.authorized_key`, `man 5 sudoers` et `man chmod`.
