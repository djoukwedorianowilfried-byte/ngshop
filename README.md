# NGSHOP — Boutique e-commerce Django

NGSHOP est une base de boutique en ligne en français, pensée pour une activité au Cameroun (prix en FCFA, téléphone et adresse de livraison). Elle comprend catalogue, catégories, recherche, fiches produits, panier de session, commande, suivi des commandes du client et administration Django.

## 1. Prérequis
- Python 3.10 ou plus récent
- pip

## 2. Installation sur Windows
Ouvrez PowerShell dans le dossier extrait :

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py manage.py migrate
py manage.py createsuperuser
py manage.py seed_demo
py manage.py runserver
```

Ouvrez http://127.0.0.1:8000 pour la boutique et http://127.0.0.1:8000/admin pour l'administration. Sur macOS/Linux, activez l'environnement avec `source .venv/bin/activate` et utilisez `python` à la place de `py`.

## 3. Administrer la boutique
1. Connectez-vous à `/admin/` avec le superutilisateur créé.
2. Créez les catégories et les produits.
3. Pour chaque produit, renseignez le nom, le slug (URL), la description, le prix en FCFA, le stock, la catégorie et la photo.
4. Cochez « En vedette » pour afficher le produit dans la sélection d'accueil et laissez « Actif » coché pour le rendre visible.
5. Gérez les commandes depuis la rubrique Commandes et mettez à jour leur statut.

La commande `python manage.py seed_demo` crée quelques catégories et produits d'exemple. Elle ne remplace pas les produits déjà présents.

## 4. Déploiement sur Microsoft Azure App Service
La configuration est préparée pour Azure App Service Linux et PostgreSQL.

1. Créez une ressource **Azure Database for PostgreSQL – Flexible Server** et une base de données pour NGSHOP. Autorisez l'accès réseau de votre App Service et conservez les identifiants en lieu sûr.
2. Créez une **Web App** Azure sous Linux avec une version Python compatible (3.11 ou 3.12).
3. Déployez le contenu de ce dossier via GitHub Actions, Azure Deployment Center ou ZIP Deploy. Le ZIP fourni contient le code source, pas les dépendances Python.
4. Dans **App Service > Configuration > Application settings**, ajoutez :
   - `SECRET_KEY` : une clé secrète aléatoire longue, différente de la valeur de développement.
   - `DEBUG` : `False`.
   - `ALLOWED_HOSTS` : `votre-app.azurewebsites.net`.
   - `CSRF_TRUSTED_ORIGINS` : `https://votre-app.azurewebsites.net`.
   - `DATABASE_URL` : chaîne PostgreSQL complète avec `sslmode=require`.
   - `SCM_DO_BUILD_DURING_DEPLOYMENT` : `true`.
5. Dans **Configuration > General settings > Startup Command**, indiquez `bash startup.sh`.
6. Redémarrez l'application. Le script exécute les migrations, collecte les fichiers statiques puis démarre Gunicorn.
7. Créez le compte administrateur depuis la console SSH/Kudu de l'App Service : `python manage.py createsuperuser`.
8. Activez HTTPS et vérifiez la page d'accueil, l'administration et un parcours de commande.

Consultez les guides Azure App Service Python et Azure Database for PostgreSQL pour les options de déploiement et de réseau qui correspondent à votre abonnement. Le déploiement ZIP seul ne crée pas la base PostgreSQL et ne configure pas les variables d'environnement à votre place.

### Base de données
- En local, NGSHOP utilise SQLite automatiquement (`db.sqlite3`).
- Si `DATABASE_URL` est défini, Django utilise PostgreSQL. C'est le choix recommandé en production sur Azure.
- Les migrations sont suivies dans `shop/migrations` et générées par Django lors du premier lancement (`makemigrations` si vous modifiez les modèles).

### Photos et fichiers médias
Les photos chargées sont stockées dans `media/`. Sur App Service, le stockage local peut être éphémère lors de certains redéploiements ou changements d'instance. Pour une boutique en production, configurez un stockage persistant (par exemple Azure Blob Storage) et des sauvegardes.

## 5. Paiements : important
Le paiement à la livraison fonctionne comme méthode de commande. L'option Mobile Money est actuellement une **demande de paiement à confirmer manuellement** : aucun débit automatique n'est effectué. Pour encaisser réellement par MTN MoMo ou Orange Money, il faudra ouvrir les comptes marchands requis, obtenir les clés API et intégrer puis tester le fournisseur choisi (webhooks, vérification de transaction, remboursements et sécurité). Ne demandez jamais aux clients de saisir leur code PIN Mobile Money sur NGSHOP.

## 6. Avant ouverture au public
- Remplacez toutes les valeurs secrètes de développement.
- Configurez un nom de domaine, HTTPS, sauvegardes PostgreSQL et stockage d'images persistant.
- Ajoutez vos coordonnées et votre politique de livraison/retour/confidentialité.
- Testez les commandes, les stocks, les accès clients et les notifications.
- Configurez une vraie passerelle de paiement si nécessaire.

## Stack
Python · Django · SQLite (local) / PostgreSQL (production) · HTML/CSS responsive · WhiteNoise · Gunicorn.
