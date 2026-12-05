# Préparation RHCE — EX294

Parcours pratique en français pour apprendre à automatiser l’administration de RHEL avec Ansible. Il s’adresse à un profil DevOps qui connaît déjà Linux et Git et souhaite maîtriser Ansible, Jinja2 et les particularités de RHEL.

La réussite d’EX294 confère le titre **Red Hat Certified Advanced System Administrator in Ansible**. Le titre **Red Hat Certified Engineer in Ansible** requiert aussi le RHCSA. Le laboratoire suit la cible publiée pour AU294. Vérifiez la version d’examen proposée à l’inscription. [EX294][ex294] · [RHCE in Ansible][rhce] · [AU294][au294]

## Démarrer

1. Construisez les quatre VM avec le [projet 00](projects/00-lab-environment/README.md).
2. Évaluez vos acquis Linux avec le [projet 01](projects/01-rhcsa-assessment/README.md).
3. Configurez Ansible et son inventaire avec le [projet 02](projects/02-ansible-configuration/README.md).
4. Préparez l’accès aux nœuds avec le [projet 03](projects/03-ssh-bootstrap/README.md).
5. Déployez et vérifiez votre premier service avec le [projet 04](projects/04-yaml-first-playbooks/README.md).

Chaque projet propose des objectifs mesurables, une construction autonome avec indices et une fiche de révision dont les réponses sont séparées. Consultez le [modèle de cours et la couverture des 25 projets](docs/pedagogy.md) pour choisir une séance locale ou un TP sur VM.

Les [scénarios de déploiement D](docs/scenarios.md) proposent des configurations à construire et à vérifier de façon autonome, dont deux ateliers d’assemblage sur l’ensemble du parc.

Les 25 projets sont accessibles depuis la [feuille de route](ROADMAP.md). Les [huit examens blancs](exams/README.md) comprennent des énoncés séparés, un correcteur par état observable et un barème de 300 points. Les trois derniers comprennent chacun 19 tâches sur 240 minutes. La [couverture des examens](EXAM-COVERAGE.md) associe tâches, preuves et limites aux [objectifs publics](EXAM-OBJECTIVES.md). Le [suivi personnel](PROGRESS.md) permet de noter les acquis.

Le [parc entreprise autonome](projects/24-enterprise-infrastructure/solution/enterprise/README.md) se construit en dix étapes puis s’exporte dans un nouveau workspace. Le chapitre propose un exercice final à repartir d’un dossier vide, une copie de confiance pour la vérification et un protocole de convergence, dérive et reconstruction.

Le [guide hors ligne](docs/offline.md) couvre la préparation en ligne, le transfert vérifié, l’installation du venv et de Galaxy, l’import de l’EE et dix défis de recherche. Il distingue la formation avec le dépôt de la simulation d’examen. Les [repères YAML, Jinja2 et RHEL](docs/reference.md) complètent les recherches. Le [journal de validation](docs/validation.md) détaille les essais exécutés et la [procédure RPM](docs/offline-rhel10.md) prépare l’intégration sur RHEL 10.

[ex294]: https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux
[rhce]: https://www.redhat.com/en/services/certification/red-hat-certified-engineer-in-ansible
[au294]: https://www.redhat.com/fr/services/training/au294-red-hat-linux-automation-with-ansible
