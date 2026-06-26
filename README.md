# CLEAR FA Academy

Sous-site **Formations** de CLEAR Afrique francophone (CESAG — Dakar, Sénégal),
développé avec **Python / Django**, conformément au cahier des charges fourni
(*CAHIER_DE_CHARGES_SOUS_SITE_FORMATIONS_CLEAR*).

> **Note importante sur le choix technique.** Le cahier des charges décrit une
> implémentation WordPress (Elementor, ACF, CPT UI, Fluent Forms...). À la
> demande explicite du commanditaire, cette plateforme a été développée en
> **Django** : chaque besoin fonctionnel du cahier des charges a été repris à
> l'identique, en remplaçant les briques WordPress par leurs équivalents
> Django natifs (voir tableau de correspondance plus bas).

Site de référence pour la structuration éditoriale : la page
[Formations & ateliers de la FGC](https://www.fgc.ch/nos-activites/les-activites-de-formations-et-ateliers-de-la-fgc)
(cartes de formation : image, catégorie, dates, lieu).
Gabarit visuel de référence : [clearfa.org](https://clearfa.org/) (bleu marine
institutionnel + accent or).

---

## 1. Arborescence fonctionnelle livrée

| Page (cahier des charges)        | App Django        | URL                          |
|-----------------------------------|--------------------|------------------------------|
| Accueil                          | `core`             | `/`                          |
| Formations (catalogue + fiche)   | `formations`       | `/formations/`               |
| Formations sur mesure            | `sur_mesure`       | `/formations-sur-mesure/`    |
| Formateurs                       | `formateurs`       | `/formateurs/`               |
| Ressources                       | `ressources`       | `/ressources/`               |
| Bourses                          | `bourses`          | `/bourses/`                  |
| Alumni                           | `alumni`           | `/alumni/`                   |
| Certifications                   | `certifications`   | `/certifications/`           |
| Inscription                      | `inscriptions`     | `/inscription/`               |
| Contact                          | `core`             | `/contact/`                  |
| Administration (back-office)     | Django Admin       | `/admin/`                    |

## 2. Correspondance WordPress → Django

| Besoin du cahier des charges               | Équivalent Django utilisé                          |
|---------------------------------------------|-----------------------------------------------------|
| CMS WordPress                               | Framework Django (Python)                           |
| Elementor (mise en page)                    | Templates Django + CSS sur mesure (`static/css`)     |
| ACF (champs personnalisés)                  | Modèles Django (`models.py` de chaque app)           |
| CPT UI (types de contenus)                  | Apps Django dédiées (formations, formateurs...)      |
| Fluent Forms / WPForms (formulaires)        | `django.forms` (inscription, contact, sur mesure)    |
| The Events Calendar                         | Champs `date_debut` / `date_fin` + filtres dans `formations` |
| RankMath (SEO)                              | Balises meta par page + `django.contrib.sitemaps`    |
| Documentation / formation administrateurs   | `docs/GUIDE_ADMINISTRATEUR.md` + Django Admin         |

## 3. Pile technique

- **Python 3 / Django 6.0**
- Base de données : **SQLite** par défaut (démarrage rapide) — **PostgreSQL recommandé en production**
- **Pillow** (gestion des images), **WhiteNoise** (fichiers statiques), **Gunicorn** (serveur d'application)
- Aucune dépendance CSS/JS externe critique : feuille de style maison (`static/css/main.css`), JS vanilla (`static/js/main.js`), polices Google Fonts (Poppins / Inter)
- Formulaires Django natifs (inscription, contact, demande de formation sur mesure)
- **Vérification humaine (anti-robot)** sur ces 3 formulaires : captcha visuel généré côté serveur (image + code à saisir), sans dépendance externe ni clé API (voir section 9)
- `django.contrib.sitemaps` pour le SEO + `robots.txt`

## 4. Installation locale

```bash
# 1. Cloner / décompresser le projet puis se placer dans le dossier
cd clearfa_academy

# 2. Créer et activer un environnement virtuel
python3 -m venv venv
source venv/bin/activate          # Windows : venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Configurer les variables d'environnement
cp .env.example .env
# → éditer .env (clé secrète, base de données, e-mail...)

# 5. Appliquer les migrations
python manage.py migrate

# 6. (Optionnel mais recommandé) Charger un contenu de démonstration complet
python manage.py seed_demo

# 7. Créer un compte administrateur
python manage.py createsuperuser

# 8. Lancer le serveur de développement
python manage.py runserver
```

Le site est alors accessible sur `http://127.0.0.1:8000/` et le back-office sur
`http://127.0.0.1:8000/admin/`.

> En local, Django utilise automatiquement `config.settings.dev` (voir `manage.py`).

### 4.1 Contenu et compte de démonstration inclus

Pour permettre une prise en main immédiate, le projet est livré avec :

- une base **`db.sqlite3`** déjà peuplée (formations, formateurs, ressources,
  bourses, alumni, certifications, témoignages, partenaires...) via la
  commande `python manage.py seed_demo` ;
- un compte administrateur de démonstration :
  - identifiant : **`admin`**
  - mot de passe : **`ClearFA2026!`**

⚠️ **Avant toute mise en production**, supprimez ce compte de démonstration
(ou changez son mot de passe) et remplacez le contenu de démonstration par le
contenu réel. Pour repartir d'une base totalement vierge :

```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
# (ne pas relancer seed_demo si vous ne voulez aucun contenu de démonstration)
```

## 5. Déploiement en production sur `academy.clearfa.org`

### 5.1 Pré-requis serveur (VPS/serveur dédié Linux — Ubuntu 22.04/24.04 recommandé)

- Python 3.11+, `pip`, `venv`
- Nginx
- PostgreSQL (recommandé) — ou laisser SQLite pour un trafic faible
- Un nom de domaine `clearfa.org` déjà configuré, avec accès à la zone DNS

### 5.2 Configuration DNS du sous-domaine

Chez le gestionnaire DNS de `clearfa.org`, ajouter :

```
Type : A (ou CNAME si hébergement mutualisé/PaaS)
Nom  : academy
Valeur : <adresse IP du serveur> (ou le nom d'hôte fourni par l'hébergeur)
TTL  : 3600
```

Une fois propagé (quelques minutes à quelques heures), `academy.clearfa.org`
pointera vers le serveur hébergeant l'application.

### 5.3 Déploiement de l'application

```bash
# Sur le serveur
sudo mkdir -p /var/www/clearfa_academy
cd /var/www/clearfa_academy
# → copier le contenu du projet ici

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Si PostgreSQL :
pip install psycopg2-binary

cp .env.example .env
# → renseigner .env avec les vraies valeurs (clé secrète générée, base de
#   données PostgreSQL, identifiants SMTP...)

export DJANGO_SETTINGS_MODULE=config.settings.prod
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

Générer une clé secrète robuste :

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5.4 Gunicorn (service systemd)

Créer `/etc/systemd/system/clearfa_academy.service` :

```ini
[Unit]
Description=Gunicorn — CLEAR FA Academy
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/clearfa_academy
EnvironmentFile=/var/www/clearfa_academy/.env
ExecStart=/var/www/clearfa_academy/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/run/clearfa_academy.sock \
    config.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now clearfa_academy
sudo systemctl status clearfa_academy
```

### 5.5 Nginx (reverse proxy + fichiers statiques/médias)

Créer `/etc/nginx/sites-available/academy.clearfa.org` :

```nginx
server {
    listen 80;
    server_name academy.clearfa.org www.academy.clearfa.org;

    location /static/ {
        alias /var/www/clearfa_academy/staticfiles/;
    }
    location /media/ {
        alias /var/www/clearfa_academy/media/;
    }

    location / {
        proxy_pass http://unix:/run/clearfa_academy.sock;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/academy.clearfa.org /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

### 5.6 Certificat SSL (HTTPS)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d academy.clearfa.org -d www.academy.clearfa.org
```

Certbot configure automatiquement le renouvellement et la redirection HTTPS.
Une fois le certificat actif, vérifier que `.env` contient bien
`SECURE_SSL_REDIRECT=True` et `DEBUG=False`.

### 5.7 Mises à jour ultérieures

```bash
cd /var/www/clearfa_academy
source venv/bin/activate
git pull   # ou dépôt des nouveaux fichiers
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart clearfa_academy
```

## 6. Vérification humaine (anti-robot) sur les formulaires

Les formulaires **Inscription**, **Contact** et **Demande d'offre
personnalisée** (sur mesure) intègrent un captcha visuel auto-hébergé :

- une image (code à 5 caractères, légèrement bruitée) est générée à la volée
  par le serveur (`core/captcha.py`, basé sur Pillow — déjà une dépendance du
  projet) ;
- le visiteur doit saisir ce code pour que le formulaire soit accepté ;
- le code est à **usage unique** : il est invalidé dès la soumission (qu'elle
  réussisse ou échoue), et un bouton **« Actualiser le code »** permet d'en
  obtenir un nouveau sans recharger la page ;
- aucune clé API ni service tiers (Google reCAPTCHA, hCaptcha...) n'est
  nécessaire — tout fonctionne en local comme une fois déployé.

Pour ajouter cette vérification à un futur formulaire, il suffit de faire
hériter le formulaire de `core.forms.CaptchaForm` (en plus de
`forms.ModelForm`), de transmettre `request=self.request` dans
`get_form_kwargs()` de la vue, et d'inclure
`{% include "includes/captcha.html" with id_unique="mon-formulaire" %}`
dans le template, juste avant le bouton d'envoi.

> Si une protection plus robuste contre les robots avancés est souhaitée par
> la suite (trafic important, spam persistant...), ce captcha maison peut être
> remplacé par **Google reCAPTCHA v2/v3** ou **hCaptcha** ; cela nécessite
> alors la création de clés API sur le service choisi et leur configuration
> dans `.env`.

## 7. Sauvegardes recommandées

- **Base de données** : export quotidien (`pg_dump` si PostgreSQL, ou copie du
  fichier `db.sqlite3`).
- **Médias** (`/media/`) : photos, logos, documents PDF téléchargeables —
  à inclure dans la sauvegarde, car non versionnés dans le code.

## 8. Administration du contenu

Toute la gestion éditoriale (formations, formateurs, ressources, bourses,
alumni, certifications, inscriptions reçues, messages de contact) se fait
depuis le back-office Django : `https://academy.clearfa.org/admin/`.

Voir le guide pas-à-pas destiné à l'équipe CLEAR FA :
**[`docs/GUIDE_ADMINISTRATEUR.md`](docs/GUIDE_ADMINISTRATEUR.md)**.

## 9. Arborescence du projet

```
clearfa_academy/
├── config/                  # Réglages du projet (settings, urls, sitemaps)
├── core/                    # Accueil, contact, configuration globale, témoignages
├── formations/              # Catalogue de formations + fiches détaillées
├── sur_mesure/               # Formations sur mesure (page + demande d'offre)
├── formateurs/               # Fiches formateurs
├── ressources/                # Guides, webinaires, études de cas, outils
├── bourses/                    # Bourses de formation
├── alumni/                    # Communauté Alumni
├── certifications/             # Attestations, certificats, parcours certifiants
├── inscriptions/               # Formulaire d'inscription centralisé
├── templates/                # Gabarit de base + en-tête/pied de page
├── static/                   # CSS / JS maison
├── docs/                     # Documentation (ce guide + guide administrateur)
├── requirements.txt
├── .env.example
└── manage.py
```
