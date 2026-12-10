# Balalike

Balalike est une application Django de partage de balades en Belgique. Le catalogue public aide à trouver un parcours par commune et par tranche de distance. Les membres peuvent publier un récit illustré, associé à une balade validée.

Le projet est en développement : le catalogue, les comptes et le premier flux de publications fonctionnent, mais plusieurs fonctions prévues restent à construire. Voir [la documentation technique](DOCUMENTATION.md) et [la feuille de route](ROADMAP.md).

## État fonctionnel

- **Catalogue public « Les Balades »** : affiche les balades validées, leurs informations et le lien vers le tracé. La recherche par commune et tranche de distance fonctionne avec un formulaire GET.
- **Comptes** : inscription, connexion et déconnexion sont disponibles.
- **Publications** : un membre connecté peut ajouter un texte, une photo, une description accessible de la photo et choisir une balade validée. Le fil et les photos ne sont servis qu’aux membres connectés.
- **Administration Django** : permet de gérer les balades et leur statut. La création d’une proposition par un membre et son circuit complet de validation ne sont pas encore disponibles dans l’interface.

La recherche par nom de balade, les tags, les lieux de départ et d’arrivée ainsi que les likes, favoris, profils et signalements ne sont pas encore terminés. Le détail est dans [ROADMAP.md](ROADMAP.md).

## Prérequis

- Python 3.11 ou plus récent.
- PowerShell sous Windows pour les commandes ci-dessous.

Les versions Python nécessaires aux dépendances sont définies par [requirements.txt](requirements.txt).

## Installation locale

Depuis la racine du dépôt :

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

L’activation de l’environnement virtuel fait utiliser à `python` et `pip` les outils installés dans `.venv`. Si PowerShell bloque le script d’activation, autorisez-le uniquement pour la fenêtre actuelle :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Secrets et fichiers locaux

Django lit `DJANGO_SECRET_KEY` depuis `.env` avec `python-dotenv`. Si `.env` n’existe pas encore, créez-en un avec une clé générée localement :

```powershell
if (-not (Test-Path .env)) {
    python -c "from pathlib import Path; from django.core.management.utils import get_random_secret_key; p=Path('.env'); p.write_text('DJANGO_SECRET_KEY=' + get_random_secret_key() + '\n', encoding='utf-8')"
}
```

La commande laisse un `.env` déjà présent intact. Ne copiez pas son contenu dans Git, une capture d’écran ou la documentation. Le fichier est ignoré par Git. La base SQLite `db.sqlite3`, l’environnement `.venv` et les photos chargées dans `media/` sont également ignorés.

## Base de données et lancement

Après l’installation des dépendances et la création de `.env` :

```powershell
python manage.py migrate
python manage.py runserver
```

Ouvrez ensuite <http://127.0.0.1:8000/>. Pour créer un compte d’administration local :

```powershell
python manage.py createsuperuser
```

L’administration se trouve sur <http://127.0.0.1:8000/admin/>. Lorsqu’un modèle change en développement, créez et appliquez sa migration :

```powershell
python manage.py makemigrations
python manage.py migrate
```

## Routes utiles

| Route | Accès | Rôle |
| --- | --- | --- |
| `/` | Public | Catalogue des balades validées et filtres |
| `/inscription/` | Public | Création d’un compte membre |
| `/comptes/login/` | Public | Connexion |
| `/comptes/logout/` | Connecté, requête POST | Déconnexion |
| `/fil/` | Connecté | Fil des publications |
| `/publications/nouvelle/` | Connecté | Création d’une publication |
| `/admin/` | Administrateur | Administration Django |

Les photos du fil sont chargées par une route protégée ; elles ne sont pas directement exposées depuis le dossier `media/`.

## Dépendances principales

- Django : application web et ORM.
- SQLite : base de données de développement.
- Pillow : validation et lecture des images chargées.
- python-dotenv : lecture du secret Django depuis `.env`.

Le journal de travail dispose d’un modèle vierge dans [JOURNAL_IA.md](JOURNAL_IA.md) ; aucune entrée n’y a été ajoutée sans confirmation.
