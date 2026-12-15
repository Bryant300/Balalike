# Documentation de Balalike

Cette documentation décrit l’application telle qu’elle existe dans le code, et distingue ses limites des fonctions prévues. Pour l’installation, voir [README.md](README.md) ; l’état des fonctions est suivi dans [ROADMAP.md](ROADMAP.md).

## Architecture Django

- `config/` contient les réglages, les routes du projet et les points d’entrée ASGI/WSGI.
- `balades/` contient les modèles, formulaires, validations, vues, routes, administration, templates, styles et migrations.
- `db.sqlite3` est la base de développement. `media/` reçoit les photos téléversées localement.
- `.env` fournit `DJANGO_SECRET_KEY` à Django par l’intermédiaire de `python-dotenv`.

Les dépendances Python sont listées dans [requirements.txt](requirements.txt). Les données locales, les secrets et les photos sont ignorés par Git via [.gitignore](.gitignore).

## Modèles

### `Balade`

Défini dans `balades/models.py` :

| Champ | Type / règle actuelle |
| --- | --- |
| `titre` | Texte, 150 caractères maximum |
| `description` | Texte libre |
| `commune` | Texte, 100 caractères maximum ; aucune liste de communes belges n’est appliquée |
| `distance_km` | Décimal sur deux chiffres après la virgule ; la positivité n’est pas encore validée |
| `lien_trace` | URL obligatoire |
| `photo` | Image facultative lisible, jusqu’à 8 Mo |
| `auteur` | Référence à un compte Django ; la suppression du compte supprime ses balades |
| `statut` | `en_attente`, `validee` ou `refusee` ; `en_attente` par défaut |
| `creee_le` | Date de création automatique |

Les champs lieu de départ, lieu d’arrivée et tags `#` ne sont pas encore présents.

### `Publication`

Chaque publication référence un membre et une balade, avec `ForeignKey`. Elle contient un texte de 1 200 caractères maximum, une photo `ImageField`, une description textuelle de la photo obligatoire (180 caractères maximum) et une date de création. La photo est enregistrée dans `media/publications/` sous un nom généré.

Le formulaire n’autorise que les balades validées. Le modèle vérifie aussi ce statut à la validation. Le téléversement accepte les formats JPEG, PNG et WebP jusqu’à 8 Mo. Pillow vérifie que le fichier est une image lisible. `balades/validators.py` contient la limite de taille.

## Routes et accès

| Route | Vue / mécanisme | Règle d’accès |
| --- | --- | --- |
| `/` | `balades.views.accueil` | Public ; filtre toujours `Balade` sur le statut `validee` |
| `/inscription/` | `balades.views.inscription` | Public ; crée un compte Django et ouvre sa session |
| `/comptes/login/` | Vue de connexion Django | Public |
| `/comptes/logout/` | Vue de déconnexion Django | Requête POST avec jeton CSRF |
| `/fil/` | `balades.views.fil` | `login_required` ; publications liées à une balade validée, 12 par page |
| `/publications/nouvelle/` | `balades.views.creer_publication` | `login_required` ; l’auteur est le compte connecté |
| `/publications/<id>/photo/` | `balades.views.publication_photo` | `login_required` ; réponse privée et sans cache |
| `/admin/` | Administration Django | Compte administrateur |

Les visiteurs voient le catalogue, ses informations de balade et les liens de tracé ; ils ne reçoivent pas le fil des publications. Les publications liées à une balade qui n’est plus validée sont aussi exclues du fil et du service photo. Les profils et interactions sociales n’ont pas encore de routes.

Une image ajoutée à une balade est affichée dans le catalogue. L’administration Django accepte cette image lors de la création ou de la modification de la balade.

## Filtres du catalogue

Le formulaire GET de la page d’accueil transmet `commune` et `distance` à `balades.views.accueil` :

| Valeur GET `distance` | Condition |
| --- | --- |
| `lt5` | moins de 5 km |
| `5-10` | de 5 km inclus à 10 km exclus |
| `10-15` | de 10 km inclus à 15 km exclus |
| `gte15` | 15 km et plus |

La commune est recherchée sans tenir compte de la casse (`icontains`). L’interface ne propose pas encore la recherche par nom de balade ni par tag. La vue conserve également la compatibilité avec les anciennes URLs contenant une distance maximale numérique.

## Modération et limites actuelles

Les statuts existent et l’administration expose la modification du statut d’une balade. En revanche, il n’existe pas encore de formulaire membre pour proposer une nouvelle balade : l’ajout et la modération se font actuellement par l’administration Django.

La base est SQLite en développement. Les photos sont stockées localement et les URLs du fil sont protégées par connexion. Le déploiement avec une base et un stockage adaptés à la production n’est pas documenté comme terminé. Les fonctions restantes sont listées dans [ROADMAP.md](ROADMAP.md).
