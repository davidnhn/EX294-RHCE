# Défi · Remettre un nœud en état en 25 minutes

Partez d’une VM `web02` installée avec un nom générique et une adresse DHCP. Configurez la connexion privée, donnez-lui son identité, préparez Python et SSH et créez un snapshot. Le nœud doit rester accessible depuis `control` après un reboot.

Preuves attendues. La clé d’hôte correspond à l’empreinte de console. `check-node.sh web02` réussit. La route privée vise le bon adaptateur. La liste Ansible contient toujours exactement trois nœuds gérés.
