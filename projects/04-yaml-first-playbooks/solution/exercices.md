# Corrections des exercices du projet 04

Revenez aux [énoncés](../03-independent-exercises.md) pour comparer les preuves. Les exercices E1 à E4 utilisent les VM préparées et les contrôles du laboratoire.

## A · Dérive et convergence

Insérez ces tâches après la première copie du micro-TP, dans le bloc qui possède déjà son nettoyage.

```yaml
- name: Modifier le mode du fichier temporaire
  ansible.builtin.file:
    path: "{{ p04_micro_dir.path }}/index.txt"
    mode: '0600'
    state: file

- name: Mesurer la dérive
  ansible.builtin.stat:
    path: "{{ p04_micro_dir.path }}/index.txt"
  register: p04_micro_drift
```

Conservez la deuxième copie avec `mode: '0644'` et `register: p04_micro_second`. Ajoutez juste après un `stat` identique avec `register: p04_micro_repaired`, puis dupliquez la deuxième copie en utilisant `register: p04_micro_third`. Lisez le contenu avec le `slurp` existant. Remplacez `not p04_micro_second.changed` dans les assertions et ajoutez les trois autres preuves.

```yaml
- p04_micro_drift.stat.mode == '0600'
- p04_micro_second.changed
- p04_micro_repaired.stat.mode == '0644'
- not p04_micro_third.changed
```

L’assertion de contenu reste valide. La deuxième copie rétablit un attribut malgré un contenu déjà conforme. La troisième retrouve les deux propriétés attendues.

## E1 · Lire sur le bon hôte

```bash
ansible-doc -s ansible.builtin.stat
ansible web01 -m ansible.builtin.stat -a 'path=/var/www/html/index.html'
```

Dans la session SSH de `web01`, exécutez `stat -c '%a %u:%g %n' /var/www/html/index.html`. Sur la VM déployée, `exists` et `isreg` valent `true` et le module renvoie `mode: '0644'`, `uid: 0` et `gid: 0`. La commande native affiche `644 0:0` puis le même chemin. Le contrôleur assemble l’appel et les deux lectures portent sur le système de fichiers de la VM.

## E2 · Surcharger une variable sans changer le type

```bash
p=projects/04-yaml-first-playbooks
title='{"lab_site_title":"Atelier R&D"}'
ansible-playbook "$p/solution/site.yml" -e "$title"
ansible-playbook "$p/tests/verify.yml" -e "$title"
ansible-playbook "$p/solution/site.yml"
ansible-playbook "$p/tests/verify.yml"
```

Avant le retour aux valeurs par défaut, la réponse HTTP brute contient `<h1>Atelier R&amp;D</h1>`. L’échappement HTML et la valeur de titre sont deux étapes. Au troisième appel, la copie remet le titre par défaut. Le paquet et le service peuvent être déjà conformes.

## E3 · Comparer avec une chaîne

Dans un play d’observation avec `hosts: web01` et `gather_facts: false`, ajoutez ces tâches.

```yaml
- name: Renvoyer les champs utilisés
  ansible.builtin.setup:
    filter:
      - ansible_os_family
      - ansible_distribution_major_version

- name: Observer la famille et la version
  ansible.builtin.debug:
    msg:
      family: "{{ ansible_facts.os_family }}"
      major: "{{ ansible_facts.distribution_major_version }}"
      major_type: "{{ ansible_facts.distribution_major_version | type_debug }}"

- name: Reconnaître EL10
  ansible.builtin.debug:
    msg: EL10
  when:
    - ansible_facts.os_family == 'RedHat'
    - ansible_facts.distribution_major_version == '10'
```

Les deux entrées de `when` sont conjointes. Sur la VM RHEL 10, la version est une chaîne. Remplacer `'10'` par `'9'` provoque `skipped` à la dernière tâche.

## E4 · Réparer uniquement ce qui a dérivé

Sur la console de `web02`, exécutez `sudo systemctl stop httpd`. Depuis le contrôleur, relevez d’abord l’échec du vérificateur, puis rejouez le déploiement deux fois.

```bash
p=projects/04-yaml-first-playbooks
ansible-playbook "$p/tests/verify.yml" --limit web02
ansible-playbook "$p/solution/site.yml" --limit web02
ansible-playbook "$p/tests/verify.yml" --limit web02
ansible-playbook "$p/solution/site.yml" --limit web02
```

Avec le contenu par défaut déjà déployé, l’échec d’activité disparaît après la première réparation et seule la tâche de service annonce un changement. Le second rejeu donne `changed=0`. Le vérificateur contrôle aussi l’activation au boot, le mode et le contenu HTTP.
