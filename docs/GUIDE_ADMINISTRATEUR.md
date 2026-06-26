# Guide administrateur — CLEAR FA Academy

Ce guide s'adresse à l'équipe CLEAR FA chargée de mettre à jour le contenu du
site **academy.clearfa.org**, sans connaissance technique particulière.

## 1. Se connecter au back-office

1. Aller sur `https://academy.clearfa.org/admin/`
2. Saisir votre identifiant et votre mot de passe
3. Vous arrivez sur le tableau de bord, avec une section par type de contenu
   (Formations, Formateurs, Ressources, Bourses, Alumni, Certifications,
   Inscriptions, etc.)

> 🔒 Ne partagez jamais vos identifiants. Chaque membre de l'équipe doit
> disposer de son propre compte (un administrateur peut en créer depuis
> *Authentification et autorisation → Utilisateurs*).

## 2. Publier une nouvelle formation

1. Menu **Formations → Formations → Ajouter Formation**
2. Renseigner :
   - **Titre**, **image de couverture**, **thème**, **statut**
   - **Modalité** (présentiel / en ligne / hybride), **pays**, **ville**
   - **Dates** de début et de fin, **durée en jours**
   - **Prix** et **devise** (laisser le prix vide pour afficher « Sur devis »)
   - **Résumé** (s'affiche dans les listes), **Présentation**, **Objectifs
     pédagogiques**, **Programme détaillé** (une ligne par jour/module),
     **Public cible**, **Méthodes pédagogiques**
   - **Formateurs** associés (liste déroulante à choix multiples)
3. Cocher **« Mettre en avant sur la page d'accueil »** pour les formations
   prioritaires du moment (limité à quelques formations à la fois).
4. Dans la section **Documents de formation** (en bas de page), vous pouvez
   ajouter des fichiers téléchargeables (programme PDF, fiche d'inscription...).
5. Cliquer sur **Enregistrer**.

La formation apparaît automatiquement dans le catalogue (`/formations/`) et,
si elle est mise en avant, sur la page d'accueil.

## 3. Ajouter un formateur ou une formatrice

1. Menu **Formateurs → Formateurs·rices → Ajouter**
2. Renseigner nom, prénom, fonction, pays, biographie, photo, domaines
   d'expertise (séparés par des virgules)
3. Vous pouvez ajouter ses **publications** directement depuis cette même page.
4. Ce formateur sera ensuite sélectionnable dans la fiche de chaque formation.

## 4. Publier une ressource (guide, webinaire, étude de cas...)

1. Menu **Ressources → Ressources → Ajouter**
2. Choisir la **catégorie** (Guides / Webinaires / Études de cas /
   Présentations / Outils)
3. Ajouter soit un **fichier** (PDF, document), soit un **lien externe**
   (ex : vidéo YouTube d'un webinaire), soit les deux.

## 5. Gérer les bourses

1. Menu **Bourses → Bourses → Ajouter**
2. Renseigner conditions d'éligibilité, dates d'ouverture/limite/résultats,
   et éventuellement la formation associée.
3. Le **statut** (à venir / ouverte / fermée) contrôle l'affichage du badge
   sur le site.

## 6. Suivre les inscriptions reçues

1. Menu **Inscriptions → Inscriptions**
2. Chaque ligne correspond à une demande reçue via le formulaire du site.
3. Vous pouvez changer le **statut** (en attente / confirmée / liste d'attente
   / annulée) directement dans la liste, puis cliquer sur **Enregistrer**.
4. Utilisez les filtres à droite pour trier par formation, pays ou date.

## 7. Traiter les messages de contact et les demandes « sur mesure »

- **Core → Messages de contact** : messages reçus depuis la page Contact.
  Cochez **« Traité »** une fois la réponse envoyée par e-mail.
- **Sur mesure → Demandes d'offre personnalisée** : demandes reçues depuis
  la page *Formations sur mesure*.

## 8. Mettre à jour les blocs de la page d'accueil

- **Core → Configuration du site** : titre et sous-titre de la bannière,
  catalogue PDF téléchargeable, coordonnées de contact, réseaux sociaux.
  *(Il n'existe qu'une seule fiche : elle est créée automatiquement.)*
- **Core → Chiffres clés** : les compteurs (« +3000 personnes formées »...).
- **Core → Pourquoi choisir CLEAR FA ?** : les 5 atouts mis en avant.
- **Core → Partenaires** : logos affichés en page d'accueil.
- **Core → Témoignages** : choisir où chaque témoignage doit apparaître
  (accueil, page Alumni, ou les deux) via le champ **« Afficher sur »**.

## 9. Bonnes pratiques

- **Images** : privilégier des photos au format paysage (largeur > hauteur)
  pour les formations, et des photos carrées pour les portraits (formateurs,
  alumni, témoignages).
- **Dates** : pensez à mettre à jour le statut d'une formation passée
  (« Terminée ») pour qu'elle ne s'affiche plus comme « à venir ».
- **Publication** : décochez la case **« Publié »** d'un contenu pour le
  masquer du site sans le supprimer (utile pour préparer du contenu en
  brouillon).
- **Ordre d'affichage** : de nombreux contenus (atouts, partenaires,
  témoignages...) possèdent un champ **« Ordre »** : plus le nombre est
  petit, plus l'élément apparaît en premier.

## 11. Vérification humaine sur les formulaires

Les formulaires d'inscription, de contact et de demande de formation sur
mesure demandent désormais au visiteur de saisir un **code affiché dans une
image** avant l'envoi (vérification anti-robot). Ce dispositif est
entièrement automatique : vous n'avez rien à configurer ni à surveiller. Si
un visiteur signale une difficulté pour lire le code, il peut cliquer sur
**« Actualiser le code »** pour en obtenir un autre.

## 12. Besoin d'aide ?

Pour toute question technique ne trouvant pas de réponse dans ce guide,
contactez l'équipe ayant développé la plateforme, ou consultez le
[`README.md`](../README.md) du projet pour les aspects liés à l'hébergement.
