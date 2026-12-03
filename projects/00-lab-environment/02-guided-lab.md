# TP · Windows 11, VirtualBox et quatre VM

## Prédire la route et vérifier l’identité

Depuis les consoles préparées, notez l’interface attendue pour le trafic privé et le NAT. Depuis `control`, lisez `ip -br address`, `ip route show default` et `ip route get 192.168.56.11`. Vérifiez le nom retourné sur la VM par SSH après la vérification d’empreinte prévue ci-dessous. Si les interfaces diffèrent du plan, comparez leur MAC à VirtualBox avant de modifier un profil.

## Préparation par l’opérateur

1. Obtenez une ISO RHEL 10 correspondant à votre architecture. Vérifiez la somme publiée avant installation. Si vous choisissez Rocky ou AlmaLinux, prenez une ISO de série 10 et notez la distribution et sa version pour chaque VM. [Téléchargement RHEL](https://developers.redhat.com/products/rhel/download)
2. Dans VirtualBox, créez un réseau host-only avec l’adresse hôte `192.168.56.1/24` et sans DHCP. Pour chaque VM configurez un adaptateur NAT et un adaptateur host-only sur le même réseau. Notez le MAC de chaque adaptateur. Attribuez la RAM et les disques précisés dans l’[architecture](../../docs/architecture.md). Sur `infra01` attachez deux disques d’exercice indépendants du disque système. Notez les ports SATA et laissez les disques d’exercice intacts pendant l’installation.
3. Installez RHEL Minimal sur chaque disque système depuis la console. Créez `labadmin` comme utilisateur administrateur avec un mot de passe propre au laboratoire. Sélectionnez seulement le disque système dans Anaconda. Activez le réseau NAT pour l’accès aux dépôts. Abonnez RHEL par la voie prévue dans votre environnement, puis assurez-vous que les dépôts BaseOS et AppStream sont utilisables avec `dnf repolist`. Pour Rocky et AlmaLinux, utilisez leurs dépôts natifs. [Installation de RHEL 10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/html/interactively_installing_rhel_from_installation_media/index)
4. Configurez chaque VM depuis sa console. Exemple pour `web01`. Relevez l’interface et le profil déjà présents avec `nmcli device status` et `nmcli connection show`, en recoupant leur MAC avec VirtualBox. Si un profil existe déjà sur l’interface privée, modifiez ce profil avec les paramètres ci-dessous au lieu de créer un second profil.

   ```bash
   sudo hostnamectl set-hostname web01
   private_if=enp0s8  # Adapter au nom relevé depuis la console.
   sudo nmcli connection add type ethernet ifname "$private_if" con-name ex294-private \
     ipv4.method manual ipv4.addresses 192.168.56.11/24 ipv4.never-default yes \
     ipv6.method link-local connection.autoconnect yes connection.zone internal
   sudo nmcli connection up ex294-private
   ip -br address
   ip route
   ```

   Assignez `.10` à `control`, `.12` à `web02`, `.13` à `infra01`. Si firewalld est actif, vérifiez que le profil privé est dans la zone `internal` et que cette zone permet `ssh`. En cas de besoin, ajoutez `ssh` à la zone `internal` au runtime et en permanent. Conservez un accès console pendant les changements.
5. Rendez le script [prepare-node.sh](solution/prepare-node.sh) et le contrôle [check-node.sh](tests/check-node.sh) disponibles dans chaque VM, par exemple via un support de préparation ou avec `scp` une fois SSH démarré depuis la console. Lisez le script puis lancez-le depuis la console avec le nom de la VM. Exécutez le contrôle séparément.

   ```bash
   sudo bash prepare-node.sh web01
   bash check-node.sh web01
   sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
   ```

   Conservez les quatre empreintes et le relevé des disques de `infra01`. Comparez les résultats à l’[état attendu](expected-outputs/node.txt). Résolvez les écarts avant de prendre un snapshot.

## Configuration du poste d’apprentissage

6. Dans VS Code sous Windows, utilisez Remote SSH pour ouvrir `labadmin@192.168.56.10`. Comparez l’empreinte au relevé de console. Dans le terminal Linux ouvert côté VM, clonez le dépôt depuis son URL GitHub si disponible. Si le dépôt reste local sur Windows, exportez un bundle depuis PowerShell et copiez-le sur `control`. Depuis `control`, vous pouvez alors cloner le bundle et conserver l’historique.

   ```powershell
   git bundle create ex294.bundle --all
   scp ex294.bundle labadmin@192.168.56.10:~/
   ```

   ```bash
   git clone ~/ex294.bundle ~/EX294-RHCE
   cd ~/EX294-RHCE
   /usr/bin/python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements-navigator.txt
   ansible --version
   ansible-navigator --version
   ansible-inventory --graph
   ```

   Pour installer les outils de validation au même endroit, exécutez `python -m pip install -r requirements-dev.txt`. Si vous utilisez un runtime RPM Red Hat, relevez sa version et utilisez un environnement Python séparé pour le lint communautaire.
7. WSL est un poste Linux auxiliaire pour la CI et le travail Git. Placez le clone dans `~/EX294-RHCE` côté WSL. Sous Ubuntu 24.04, installez `python3-venv` et créez le venv comme à l’étape précédente. Si WSL ne joint pas le réseau host-only, passez par Remote SSH ou OpenSSH depuis Windows. Gardez les TP Linux sur les VM.
8. Depuis `control`, comparez les empreintes des trois nœuds avec votre relevé et ouvrez une première connexion manuelle à chaque nœud. Utilisez `labadmin` pour établir ce contrôle initial. Le projet 03 prépare le compte `automation`.
9. Arrêtez les quatre VM proprement, prenez les snapshots `00-clean` de la série et redémarrez. Pour le diagnostic RHCSA, préparez un second snapshot sur `infra01` après installation du matériel des stations. Après le projet 03, prenez `03-ready` avec le compte d’automatisation. [Restauration](reset/README.md)

Avant le travail hors ligne, vérifiez que les ressources locales permettent une réinstallation des paquets nécessaires. Pour un TP de reconstruction, choisissez soit un dépôt de laboratoire disponible sur le réseau privé, soit des paquets déjà téléchargés et un scénario documenté. Un miroir ou un média local complet est requis si le snapshot cible ne comporte que le système minimal et que le NAT est coupé.
