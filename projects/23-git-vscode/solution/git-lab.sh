#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.."; pwd -P)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT

git init --bare --initial-branch=main "$work/origin.git"
git clone "$work/origin.git" "$work/first"
cd -- "$work/first"
git switch -c practice/runtime
cp -- "$repo/projects/23-git-vscode/solution/git-demo-play.yml" site.yml
printf '/resultat.txt\n' > .gitignore

# add -N rend visible le nouveau fichier dans le diff sans en indexer le texte.
git add -N site.yml
git diff --check
git diff -- site.yml
export ANSIBLE_CONFIG="$repo/ansible.cfg" ANSIBLE_NAVIGATOR_CONFIG="$repo/ansible-navigator.yml"
export ANSIBLE_HOST_KEY_CHECKING=True ANSIBLE_NOCOLOR=1
ansible-playbook -i localhost, site.yml --syntax-check
ansible-playbook -i localhost, site.yml
printf "Formation EX294 · dépôt d'exercice\n" > "$work/expected.txt"
git diff --no-index -- "$work/expected.txt" resultat.txt
git add -- site.yml .gitignore
git diff --cached --check
git diff --cached --stat
git -c user.name='EX294 Lab' -c user.email='ex294@example.invalid' commit -m 'Publier un play de pratique'
git push -u origin practice/runtime
sha=$(git rev-parse HEAD)
remote=$(git ls-remote --exit-code origin refs/heads/practice/runtime)
[[ $sha == "${remote%%$'\t'*}" ]]

git clone --branch practice/runtime "$work/origin.git" "$work/second"
cd -- "$work/second"
[[ $(git rev-parse HEAD) == "$sha" ]]
ansible-navigator run site.yml -i localhost, -m stdout --ee false --pae false --osc4 false
git diff --no-index -- "$work/expected.txt" resultat.txt
ansible-playbook -i localhost, site.yml | tee "$work/replay.log"
grep -F 'changed=0' "$work/replay.log"
printf 'OK · commit %s, résultat identique dans le second clone\n' "$sha"
