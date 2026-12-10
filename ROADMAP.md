# Feuille de route Balalike

Balalike n’est pas terminé. Cette feuille de route distingue les fonctions présentes dans le code des éléments partiels et prévus. La description technique détaillée se trouve dans [DOCUMENTATION.md](DOCUMENTATION.md), et l’installation dans [README.md](README.md).

## Fonctionnel

- Catalogue public « Les Balades » limité aux balades validées.
- Filtres GET par commune et tranches de distance : moins de 5 km, 5 à moins de 10 km, 10 à moins de 15 km, 15 km et plus.
- Liens de tracé dans le catalogue.
- Inscription, connexion et déconnexion avec les vues Django.
- Fil des publications réservé aux membres connectés.
- Création d’une publication avec texte, photo, description accessible, auteur connecté et balade validée associée.
- Accès aux photos derrière une vue qui exige une connexion ; images JPEG, PNG ou WebP de 8 Mo maximum.
- Gestion des statuts de balade dans l’administration Django.

## Socle partiel à compléter

- Le modèle `Balade` contient titre, description, commune, distance, lien de tracé, auteur et statut. Il lui manque les lieux de départ et d’arrivée, les tags, une contrainte de distance positive et une validation qui limite la commune aux communes belges.
- L’administrateur peut créer ou modifier une balade et son statut, mais les membres ne disposent pas encore d’un formulaire pour soumettre une proposition. Le circuit utilisateur « proposition, puis décision de l’administrateur » reste à relier.
- La recherche par nom de balade et par tags n’est pas disponible. La recherche par commune et distance fonctionne.
- La direction visuelle BryanOS est en place dans les pages principales. Le monogramme B visible est encore un rendu CSS ; l’asset final du logo en ruban de verre reste à intégrer.
- Les photos sont stockées localement. Un stockage de fichiers adapté au déploiement n’est pas configuré.

## Prévu

- Ajouter la recherche par nom de balade.
- Ajouter les tags `#` pour catégoriser et filtrer les balades.
- Compléter le modèle et le formulaire de proposition de balade, puis le circuit de validation/refus dans l’administration.
- Ajouter les lieux de départ et d’arrivée, la validation des communes belges et la règle de distance strictement positive.
- Ajouter les profils, les likes, les favoris et les signalements. Aucune de ces interactions n’est actuellement simulée par un faux bouton.
- Préparer le déploiement : configuration de production, stockage des photos, gestion des médias et vérifications de sécurité adaptées à l’hébergement.
- Ajouter une couverture de tests pour les règles d’accès, filtres, statuts, formulaires, validations d’images et service photo.

## Repère de marque

Conserver le fond clair à grille discrète, le bleu profond/fjord, les accents ambrés, les titres élégants, l’effet verre et une composition aérée inspirée des fils sociaux. Le logo Balalike visé est un B formé par un ruban de verre. Voir [JOURNAL_IA.md](JOURNAL_IA.md) pour consigner les décisions futures sans les mélanger aux fonctionnalités confirmées.
