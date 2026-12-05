# Architecture du parc entreprise

## Réseau et services

```mermaid
flowchart LR
    C["Contrôleur · réseau privé"] -->|"SSH vérifié"| W1["web01 · Apache et autofs"]
    C -->|"SSH vérifié"| W2["web02 · Apache et autofs"]
    C -->|"SSH vérifié"| I["infra01 · NFS et archivage"]
    I -->|"HTTP dans internal"| W1
    I -->|"HTTP dans internal"| W2
    W1 -->|"NFSv4 ro TCP 2049"| I
    W2 -->|"NFSv4 ro TCP 2049"| I
    I --- D["Disque dédié facultatif"]
```

Les RPM sont sous une URL file:// sur chaque VM. Les métadonnées et les paquets ont chacun leur contrôle de signature. Le serveur NFS autorise les deux adresses exactes en lecture seule et applique `root_squash`. Les clients ont deux parcours, une entrée persistante fstab et un montage à la demande. Le stockage facultatif ajoute des montages gardés et un témoin. Le service NFS fonctionne aussi sans disque supplémentaire.

## Contrôleur et runtimes

```mermaid
flowchart LR
    X["Workspace exporté"] --> A["Core natif"]
    X --> B["Navigator natif"]
    X --> E["Navigator dans EE attesté"]
    X --> V["Dev Container préchargé"]
    B --> A
    A --> J["Inventaire puis rendu Jinja"]
    E --> J
    V --> J
    J -->|"Arguments du module via SSH"| M["État observé sur la VM"]
```

Le contrôleur charge YAML, lit Vault, sélectionne les hôtes et évalue Jinja pour chaque tâche. La cible reçoit les arguments et exécute les modules. `assert` et `debug` rendent directement sur le contrôleur. `setup` collecte les faits depuis la VM. `template` rend localement, transfère le résultat et détermine sur la cible si les octets ou les attributs doivent changer. Un module comme `systemd_service` examine l’état avant d’agir quand on demande `started`. Avec `reloaded`, le handler fait l’action à chaque invocation, d’où sa notification conditionnée par un changement réel.

## Rôles

```mermaid
flowchart TB
    S["site.yml"] --> C["repositories · packages · baseline"]
    S --> A["accounts · SSH · Vault"]
    S --> W["web · SELinux · firewalld"]
    S --> I["storage · nfs_server · backup"]
    S --> N["nfs_client"]
    S --> R["reports · ex294_local_notice"]
    W --> SE["redhat.rhel_system_roles.selinux"]
    R --> ER["Rôle installé depuis archive"]
```

Les garde-fous du marqueur et du disque, le script d’archive déterministe et les lecteurs de vérification ont été repris des projets précédents. Ils sont présents dans le dossier autonome. Le garde du disque exige dans cette variante une réservation existante. Les fichiers de la solution historique du projet 24 ne sont pas des dépendances de cette variante.

## Dépendances d’exécution

```mermaid
flowchart LR
    P["Identités et clé RPM"] --> R["Dépôt vérifié"] --> G["Paquets et socle"]
    G --> A["Comptes et clés"]
    G --> H["Fichiers web puis SELinux et HTTP"]
    G --> L["Stockage facultatif"]
    L --> F["Export NFS puis pare-feu"]
    F --> B["Archive et timer"]
    F --> M["fstab et autofs"]
    A --> Q["Rapports"]
    H --> Q
    M --> Q
    B --> Q
```

Chaque play est bloquant en cas d’erreur. Le rôle NFS recharge l’export avant le play client. L’archive lit le fichier source sur infra01 et le range hors de l’export. Le rapport matériel compare des faits observés à des mesures natives indépendantes. Le catalogue de services est une déclaration, dont les services sont ensuite observés un par un.

## Circulation des variables

```mermaid
flowchart LR
    D["Defaults de rôle"] --> R["Résolution par hôte"]
    G["group_vars all et groupes"] --> R
    H["host_vars"] --> R
    I["vars internes de rôle"] --> R
    X["Entrées opérateur et Vault"] --> R
    F["Facts collectés et hostvars"] --> R
    R --> J["Arguments du module et templates"]
```

## Validation

```mermaid
sequenceDiagram
    participant O as Opérateur
    participant C as Copie de confiance
    participant V as Trois VM RHEL
    O->>C: Atteste adresses, entrées et snapshot
    O->>V: Déploie
    C->>V: Vérifie état, accès et rapports
    O->>V: Rejoue avec les mêmes entrées
    C->>V: Vérifie état et zéro changement
    O->>V: Applique une dérive autorisée puis répare
    O->>V: Redémarre les VM
    C->>V: Compare boot IDs et état
    O->>V: Restaure un snapshot propre et redéploie
    C->>V: Vérifie la reconstruction
```
