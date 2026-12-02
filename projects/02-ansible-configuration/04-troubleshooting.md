# Incidents d’inventaire

1. Utilisez `broken-examples/wrong-group.yml` comme première source du script de vérification. La structure YAML est valide. Identifiez l’assertion sur le groupe et comparez avec `ansible-inventory --graph`.
2. Lancez `ansible --version` depuis un sous-répertoire. Si un autre fichier est utilisé, revenez à la racine ou indiquez explicitement la configuration. Contrôlez avec `ansible-config dump --only-changed`.
3. Omettez les guillemets d’un pattern simple contenant `&` dans un shell interactif et observez le découpage. Utilisez ensuite les guillemets et `--list-hosts`.
4. Si Navigator demande de tirer une image, lisez sa configuration effective et l’état de `execution-environment.enabled`. Lancez depuis la racine avec le venv actif.
