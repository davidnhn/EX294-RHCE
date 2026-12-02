# Incidents

| Symptôme | Preuve à chercher | Correction |
| --- | --- | --- |
| Le rôle est introuvable après installation | Contrôler le FQCN, le chemin de collection et collection list dans le même runtime | Installer le tarball dans un chemin recherché |
| La collection refuse Core 2.16 | Lire requires_ansible et ansible --version | Installer la version choisie dans requirements.yml |
| Le rôle de temps ne charge pas la source | Lire chronyc sources et les guides du rôle disponible | Choisir une source joignable et la variable du rôle installé |
