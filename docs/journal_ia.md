# Journal d'usage de l'IA

J'utilise Claude comme un outil pour mieux comprendre ce que je fais. Il ne fait pas le projet a ma place : il m'explique les notions, le code fourni et les erreurs, comme un prof particulier. C'est moi qui tape les commandes, qui lis les resultats et qui decide. Avant de lancer une commande, je dois savoir ce qu'elle va faire. Je ne lui envoie jamais mes cles AWS, mon numero de compte ni mes secrets GitHub.

| Date et etape | Outil IA et objectif du prompt | Ce que j'ai retenu | Ce que j'ai verifie, modifie ou rejete |
|---|---|---|---|
| 16/12 - fiche 1 | Claude : m'aider a comprendre le code Terraform du prof (provider, variables, vpc, eks, outputs) | Le plan de controle est gere par AWS et les noeuds sont dans les sous-reseaux prives. On utilise LabRole parce que le Learner Lab interdit de creer des roles | J'ai lu chaque fichier moi-meme et j'ai controle le plan (21 ressources) avant de taper yes |
| 16/12 - fiche 1 | Claude : comprendre pourquoi il faut 2 noeuds et ou se trouve le reglage | Une t3.small porte environ 11 pods. Kubernetes en prend deja 6 et Argo CD en ajoutera environ 7, donc un seul noeud ne suffit pas | Claude m'a montre la commande sed pour passer scaling_config de 1 a 2. Je l'ai comprise avant de la lancer, j'ai verifie avec git diff que seul eks.tf avait change, et je sais expliquer desired, min et max |
| 16/12 - fiche 1 | Claude : comprendre update-kubeconfig et les pods de kube-system | Le kubeconfig contient l'adresse du cluster et dit a kubectl de s'identifier avec mes cles AWS. aws-node donne les IP aux pods, kube-proxy gere le reseau et coredns le DNS | J'ai verifie moi-meme : 2 noeuds Ready et 6 pods Running. Ensuite j'ai lance terraform destroy et controle qu'il ne restait plus rien qui coute |
