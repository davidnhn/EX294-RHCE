# Correction · Allouer puis étendre un volume sur le disque réservé

La [correction](deployment.yml) vérifie avant la préparation la source effective des points déjà montés. Un retour `findmnt` égal à 1 correspond à un point absent. Un point monté doit résoudre vers le LV prévu. Le point d’entrée poursuit ensuite avec le [play gardé](site.yml). Le VG absent passe par la réservation et la préparation. Sur le VG existant, `p15_lv_only=true` passe directement au contrôle de capacité et au contrôle d’identité. Le lecteur compare les extents nécessaires aux extents libres. Les tailles absolues et `shrink: false` protègent le rejeu.

```bash
p=projects/15-storage-lvm
read -r -p 'Lien by-id vérifié sur la console : ' disk
opts=(-e "p15_disk=$disk" -e p15_confirm=true)
ansible-playbook "$p/solution/deployment.yml" "${opts[@]}" -e p15_data_size=2g
ansible-playbook "$p/tests/verify.yml" "${opts[@]}" -e p15_data_size=2g
```

Uniquement après ce contrôle, créez sur la console de `infra01` un témoin nommé `/srv/ex294-data/extension-witness.txt` avec `printf '%s\n' 'Témoin EX294 avant extension' | sudo tee /srv/ex294-data/extension-witness.txt`. Relevez sa somme avec `sha256sum` sur cette VM. Depuis control, agrandissez et contrôlez avec la valeur relevée.

```bash
read -r -p 'SHA-256 du témoin initial : ' witness
bash scripts/check-convergence.sh --expect-hosts infra01 "$p/solution/deployment.yml" "$p/tests/verify.yml" "${opts[@]}" -e p15_data_size=3g -e p15_lv_only=true -e "p15_witness_sha256=$witness"
```

Rejouez le vérificateur après le reboot prévu, toujours avec `p15_data_size=3g` et la même somme. Sous WSL, lancez `python3 -m unittest discover -s projects/15-storage-lvm/tests`. Les fixtures d’extents prouvent notamment `896` requis face à `895` libres, puis l’acceptation à `896`. Le test de source active étrangère passe un autre nom de périphérique au vérificateur sans créer de montage.

[Revenir à l’énoncé](../07-deployment.md)
