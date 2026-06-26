"""
Commande de démonstration : peuple la base avec un contenu réaliste
(formations, formateurs, ressources, bourses, alumni, témoignages...)
afin de pouvoir présenter immédiatement une plateforme fonctionnelle.

Usage :
    python manage.py seed_demo
"""
import datetime
import io
import random

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from django.utils import timezone

from alumni.models import AlumniMembre, EvenementAlumni, OpportuniteAlumni
from bourses.models import Bourse
from certifications.models import Certification, ParcoursCertifiant
from core.models import AtoutCLEAR, ChiffreCle, Partenaire, SiteConfiguration, Temoignage
from formateurs.models import Formateur, Publication
from formations.models import DocumentFormation, Formation, Pays, Theme
from ressources.models import CategorieRessource, Ressource
from sur_mesure.models import DomaineIntervention, ReferenceClient

try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_DISPONIBLE = True
except ImportError:
    PIL_DISPONIBLE = False


PALETTE = ["#0f2a4a", "#1d4a82", "#c99a2e", "#14365f", "#2b5a8e", "#a87f1f"]


def image_placeholder(texte, taille=(800, 500), nom_fichier="placeholder.png"):
    """Génère une image PNG simple (fond coloré + initiales/texte) à utiliser comme visuel de démonstration."""
    if not PIL_DISPONIBLE:
        return None
    couleur = random.choice(PALETTE)
    img = Image.new("RGB", taille, color=couleur)
    draw = ImageDraw.Draw(img)
    try:
        police = ImageFont.load_default(size=max(28, taille[0] // 14))
    except TypeError:
        police = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), texte, font=police)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((taille[0] - w) / 2, (taille[1] - h) / 2), texte, fill="#ffffff", font=police)
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    return ContentFile(buffer.getvalue(), name=nom_fichier)


class Command(BaseCommand):
    help = "Peuple la base de données avec un contenu de démonstration pour CLEAR FA Academy."

    def handle(self, *args, **options):
        self.stdout.write("Création du contenu de démonstration CLEAR FA Academy...")

        self.creer_configuration()
        self.creer_chiffres_cles()
        self.creer_atouts()
        self.creer_partenaires()
        themes = self.creer_themes()
        pays = self.creer_pays()
        formateurs = self.creer_formateurs(pays)
        formations = self.creer_formations(themes, pays, formateurs)
        self.creer_categories_et_ressources()
        self.creer_bourses(formations)
        self.creer_alumni(formations)
        self.creer_certifications(formations)
        self.creer_sur_mesure()
        self.creer_temoignages()

        self.stdout.write(self.style.SUCCESS("Contenu de démonstration créé avec succès."))

    # ------------------------------------------------------------------
    def creer_configuration(self):
        SiteConfiguration.get_solo()
        self.stdout.write("  • Configuration du site OK")

    def creer_chiffres_cles(self):
        donnees = [
            ("+3000", "personnes formées", "🎓", 1),
            ("+100", "formateurs internationaux", "👩‍🏫", 2),
            ("+40 ans", "d'expérience", "📅", 3),
        ]
        for valeur, libelle, icone, ordre in donnees:
            ChiffreCle.objects.get_or_create(libelle=libelle, defaults={"valeur": valeur, "icone": icone, "ordre": ordre})
        self.stdout.write("  • Chiffres clés OK")

    def creer_atouts(self):
        donnees = [
            ("Expertise internationale", "Un réseau de plus de 100 experts praticiens et académiques reconnus à l'échelle internationale.", "🌍"),
            ("Certification reconnue", "Des attestations et certificats valorisant vos compétences auprès de votre organisation.", "📜"),
            ("Approche pratique", "Des formations centrées sur des études de cas réels et des outils directement applicables.", "🛠"),
            ("Réseau régional", "Une communauté active de praticien·nes du suivi-évaluation en Afrique francophone.", "🤝"),
            ("Accompagnement post-formation", "Un suivi et un accès continu à nos ressources après chaque formation.", "📈"),
        ]
        for i, (titre, description, icone) in enumerate(donnees, start=1):
            AtoutCLEAR.objects.get_or_create(titre=titre, defaults={"description": description, "icone": icone, "ordre": i})
        self.stdout.write("  • Atouts CLEAR FA OK")

    def creer_partenaires(self):
        noms = ["CESAG", "Global Evaluation Initiative (GEI)", "Banque mondiale", "UNICEF", "AFD", "3ie"]
        for i, nom in enumerate(noms, start=1):
            partenaire, cree = Partenaire.objects.get_or_create(nom=nom, defaults={"ordre": i})
            if cree and not partenaire.logo:
                fichier = image_placeholder(nom, taille=(300, 160), nom_fichier=f"partenaire-{i}.png")
                if fichier:
                    partenaire.logo.save(fichier.name, fichier, save=True)
        self.stdout.write("  • Partenaires OK")

    def creer_themes(self):
        noms = [
            "Suivi-évaluation",
            "Données probantes et politiques publiques",
            "Gestion axée sur les résultats (GRD)",
            "Genre et inclusion",
            "Évaluation d'impact",
        ]
        themes = []
        for nom in noms:
            theme, _ = Theme.objects.get_or_create(nom=nom)
            themes.append(theme)
        self.stdout.write("  • Thèmes OK")
        return themes

    def creer_pays(self):
        noms = ["Sénégal", "Côte d'Ivoire", "Bénin", "Togo", "Burkina Faso", "Madagascar"]
        pays_list = []
        for nom in noms:
            p, _ = Pays.objects.get_or_create(nom=nom)
            pays_list.append(p)
        self.stdout.write("  • Pays OK")
        return pays_list

    def creer_formateurs(self, pays):
        donnees = [
            ("Aïssatou", "Diallo", "Experte en suivi-évaluation", "Évaluation d'impact, GRD, Genre"),
            ("Komi", "Adjevi", "Spécialiste en données probantes", "Données probantes, Politiques publiques"),
            ("Fatoumata", "Keita", "Consultante en gestion axée sur les résultats", "GRD, Suivi-évaluation, Formation de formateurs"),
            ("Jean-Baptiste", "Nkurunziza", "Chercheur en évaluation d'impact", "Évaluation d'impact, Méthodes quantitatives"),
            ("Awa", "Sow", "Experte en genre et inclusion", "Genre et inclusion, Évaluation participative"),
            ("Edoé", "Mensah", "Praticien en suivi-évaluation de projets", "Suivi-évaluation, GRD"),
        ]
        formateurs = []
        for i, (prenom, nom, fonction, expertises) in enumerate(donnees, start=1):
            formateur, cree = Formateur.objects.get_or_create(
                prenom=prenom, nom=nom,
                defaults={
                    "fonction_titre": fonction,
                    "expertises": expertises,
                    "pays": random.choice(pays).nom,
                    "biographie": (
                        f"{prenom} {nom} est {fonction.lower()}, avec plus de dix ans d'expérience dans "
                        "l'accompagnement d'organisations publiques et de la société civile en Afrique "
                        "francophone. Il/Elle intervient régulièrement pour CLEAR FA Academy sur des "
                        "missions de formation, d'appui technique et de recherche appliquée."
                    ),
                    "ordre": i,
                },
            )
            if cree:
                fichier = image_placeholder(f"{prenom[0]}{nom[0]}", taille=(400, 400), nom_fichier=f"formateur-{i}.png")
                if fichier:
                    formateur.photo.save(fichier.name, fichier, save=True)
                Publication.objects.create(
                    formateur=formateur,
                    titre=f"Note méthodologique — {fonction}",
                    annee=2024,
                )
            formateurs.append(formateur)
        self.stdout.write("  • Formateurs OK")
        return formateurs

    def creer_formations(self, themes, pays, formateurs):
        aujourdhui = timezone.localdate()
        donnees = [
            ("Initiation au suivi-évaluation de projets", themes[0], "presentiel", 5, 600, True),
            ("Données probantes pour l'action publique", themes[1], "en_ligne", 3, 350, True),
            ("Gestion axée sur les résultats de développement (GRD)", themes[2], "hybride", 4, 500, True),
            ("Intégrer le genre dans les évaluations", themes[3], "presentiel", 3, 400, False),
            ("Méthodes d'évaluation d'impact", themes[4], "presentiel", 6, 750, True),
            ("Conception de cadres logiques et de cadres de résultats", themes[2], "en_ligne", 2, 250, False),
            ("Collecte et analyse de données qualitatives", themes[0], "hybride", 4, 450, False),
            ("Communiquer les résultats d'évaluation aux décideurs", themes[1], "presentiel", 2, 300, False),
        ]
        formations = []
        for i, (titre, theme, modalite, duree, prix, mise_en_avant) in enumerate(donnees, start=1):
            debut = aujourdhui + datetime.timedelta(days=20 * i)
            formation, cree = Formation.objects.get_or_create(
                titre=titre,
                defaults={
                    "theme": theme,
                    "modalite": modalite,
                    "pays": random.choice(pays) if modalite != "en_ligne" else None,
                    "ville": "Dakar" if modalite != "en_ligne" else "",
                    "date_debut": debut,
                    "date_fin": debut + datetime.timedelta(days=duree - 1),
                    "duree_jours": duree,
                    "prix": prix,
                    "devise": "EUR",
                    "places_disponibles": 25,
                    "resume": f"Une formation de {duree} jours pour renforcer vos compétences en {theme.nom.lower()}.",
                    "description": (
                        f"Cette formation sur « {titre} » permet aux participant·es de consolider leurs "
                        "compétences pratiques et théoriques, à travers des études de cas issues du contexte "
                        "africain francophone et des mises en situation concrètes encadrées par nos experts."
                    ),
                    "objectifs_pedagogiques": (
                        "À l'issue de la formation, les participant·es seront en mesure de :\n"
                        "- maîtriser les concepts clés du domaine ;\n"
                        "- appliquer les outils et méthodes présentés à leur contexte professionnel ;\n"
                        "- élaborer un plan d'action pour leur organisation."
                    ),
                    "programme_detaille": (
                        "Jour 1 — Introduction et cadrage conceptuel\n"
                        "Jour 2 — Outils et méthodes\n"
                        "Jour 3 — Études de cas pratiques\n"
                        "Jour 4 — Atelier d'application\n"
                        "Jour 5 — Restitution et plan d'action"
                    )[: 60 + duree * 40],
                    "public_cible": "Professionnel·les du suivi-évaluation, cadres d'ONG, agents de l'administration publique, chargé·es de programmes.",
                    "methodes_pedagogiques": "Exposés interactifs, travaux de groupe, études de cas, mises en situation et retours d'expérience.",
                    "statut": "inscriptions_ouvertes" if mise_en_avant else "a_venir",
                    "mise_en_avant": mise_en_avant,
                },
            )
            if cree:
                fichier = image_placeholder(theme.nom, taille=(800, 500), nom_fichier=f"formation-{i}.png")
                if fichier:
                    formation.image.save(fichier.name, fichier, save=True)
                formation.formateurs.set(random.sample(formateurs, k=min(2, len(formateurs))))
                doc = ContentFile(
                    f"Programme détaillé — {titre}\nCLEAR FA Academy\n".encode("utf-8"),
                    name=f"programme-{i}.txt",
                )
                DocumentFormation.objects.create(formation=formation, titre="Programme détaillé (texte)", fichier=doc)
            formations.append(formation)
        self.stdout.write("  • Formations OK")
        return formations

    def creer_categories_et_ressources(self):
        categories_data = [
            ("Guides", "📘"), ("Webinaires", "🎥"), ("Études de cas", "📊"),
            ("Présentations", "🖥"), ("Outils", "🧰"),
        ]
        categories = []
        for nom, icone in categories_data:
            cat, _ = CategorieRessource.objects.get_or_create(nom=nom, defaults={"icone": icone})
            categories.append(cat)

        titres = [
            "Guide pratique du suivi-évaluation participatif",
            "Webinaire — Introduction aux données probantes",
            "Étude de cas : évaluation d'impact au Bénin",
            "Présentation — Cadres de résultats GRD",
            "Outil de collecte de données mobile",
            "Guide de rédaction des rapports d'évaluation",
            "Webinaire — Genre et évaluation",
            "Boîte à outils de capitalisation d'expériences",
        ]
        for i, titre in enumerate(titres, start=1):
            categorie = categories[i % len(categories)]
            ressource, cree = Ressource.objects.get_or_create(
                titre=titre,
                defaults={
                    "categorie": categorie,
                    "description": (
                        f"{titre}. Une ressource produite par CLEAR FA Academy pour appuyer les praticien·nes "
                        "du suivi-évaluation et des politiques publiques fondées sur les données probantes."
                    ),
                    "auteur_ou_source": "CLEAR FA Academy",
                    "date_publication": timezone.localdate() - datetime.timedelta(days=30 * i),
                },
            )
            if cree:
                fichier_img = image_placeholder(categorie.nom, taille=(700, 420), nom_fichier=f"ressource-{i}.png")
                if fichier_img:
                    ressource.image_couverture.save(fichier_img.name, fichier_img, save=True)
                if categorie.nom == "Webinaires":
                    ressource.lien_externe = "https://www.youtube.com/@CLEARFA"
                    ressource.save()
                else:
                    doc = ContentFile(f"{titre}\nCLEAR FA Academy\n".encode("utf-8"), name=f"ressource-{i}.txt")
                    ressource.fichier.save(doc.name, doc, save=True)
        self.stdout.write("  • Ressources OK")

    def creer_bourses(self, formations):
        aujourdhui = timezone.localdate()
        donnees = [
            ("Bourse d'excellence CLEAR FA — Jeunes professionnel·les", "ouverte"),
            ("Bourse de mobilité régionale en suivi-évaluation", "a_venir"),
        ]
        for i, (titre, statut) in enumerate(donnees, start=1):
            bourse, cree = Bourse.objects.get_or_create(
                titre=titre,
                defaults={
                    "description": f"{titre} : une opportunité de financement partiel ou total pour suivre une formation CLEAR FA Academy.",
                    "conditions": "Être ressortissant·e d'un pays d'Afrique francophone, justifier d'une expérience professionnelle pertinente, soumettre une lettre de motivation.",
                    "couverture": "Prise en charge des frais de formation (jusqu'à 100%)",
                    "formation_associee": random.choice(formations) if formations else None,
                    "date_ouverture": aujourdhui - datetime.timedelta(days=10),
                    "date_limite": aujourdhui + datetime.timedelta(days=30 * i),
                    "date_resultats": aujourdhui + datetime.timedelta(days=30 * i + 15),
                    "statut": statut,
                },
            )
            if cree:
                fichier = image_placeholder("Bourse CLEAR FA", taille=(800, 500), nom_fichier=f"bourse-{i}.png")
                if fichier:
                    bourse.image.save(fichier.name, fichier, save=True)
        self.stdout.write("  • Bourses OK")

    def creer_alumni(self, formations):
        donnees = [
            ("Mariam Cissé", "Sénégal", "Ministère de l'Économie", "Chargée de suivi-évaluation"),
            ("Yao Kouassi", "Côte d'Ivoire", "PNUD", "Spécialiste GRD"),
            ("Hervé Tossou", "Bénin", "ONG ActionAid", "Coordonnateur de programmes"),
            ("Nadia Traoré", "Burkina Faso", "Ministère de la Santé", "Responsable M&E"),
            ("Olivia Randria", "Madagascar", "UNICEF", "Chargée d'évaluation"),
        ]
        for i, (nom, p, org, fonction) in enumerate(donnees, start=1):
            membre, cree = AlumniMembre.objects.get_or_create(
                nom_complet=nom,
                defaults={
                    "pays": p, "organisation_actuelle": org, "fonction_actuelle": fonction,
                    "annee_formation": 2022 + (i % 3),
                    "formation_suivie": random.choice(formations) if formations else None,
                    "ordre": i,
                },
            )
            if cree:
                fichier = image_placeholder(nom.split()[0][0] + nom.split()[1][0], taille=(300, 300), nom_fichier=f"alumni-{i}.png")
                if fichier:
                    membre.photo.save(fichier.name, fichier, save=True)

        opportunites = [
            ("emploi", "Chargé·e de suivi-évaluation — ONG internationale"),
            ("appel_a_candidatures", "Appel à candidatures — Forum régional de l'évaluation"),
            ("bourse", "Bourse de recherche appliquée en évaluation d'impact"),
        ]
        for type_opp, titre in opportunites:
            OpportuniteAlumni.objects.get_or_create(
                titre=titre,
                defaults={
                    "type_opportunite": type_opp,
                    "description": f"{titre}. Diffusé auprès du réseau Alumni CLEAR FA Academy.",
                    "date_limite": timezone.localdate() + datetime.timedelta(days=45),
                },
            )

        evenements = [
            ("webinaire", "Webinaire Alumni — Retour d'expérience terrain", 20),
            ("rencontre", "Rencontre régionale des Alumni CLEAR FA", 60),
            ("conference", "Conférence annuelle de l'évaluation en Afrique francophone", -30),
        ]
        for type_evt, titre, jours in evenements:
            EvenementAlumni.objects.get_or_create(
                titre=titre,
                defaults={
                    "type_evenement": type_evt,
                    "description": f"{titre}, organisé par CLEAR FA Academy pour sa communauté d'anciens participants.",
                    "date_debut": timezone.now() + datetime.timedelta(days=jours),
                    "lieu_ou_lien": "En ligne" if type_evt == "webinaire" else "Dakar, Sénégal",
                },
            )
        self.stdout.write("  • Alumni OK")

    def creer_certifications(self, formations):
        Certification.objects.get_or_create(
            titre="Attestation de participation CLEAR FA Academy",
            type_certification="attestation",
            defaults={"description": "Délivrée à tout·e participant·e ayant suivi l'intégralité d'une formation CLEAR FA Academy."},
        )
        Certification.objects.get_or_create(
            titre="Certificat de réussite en suivi-évaluation",
            type_certification="certificat",
            defaults={
                "description": "Délivré aux participant·es ayant validé l'ensemble des évaluations d'une formation certifiante.",
                "criteres_obtention": "Assiduité ≥ 80% et validation de l'évaluation finale.",
            },
        )
        parcours, cree = ParcoursCertifiant.objects.get_or_create(
            titre="Parcours certifiant en suivi-évaluation et GRD",
            defaults={
                "description": "Un parcours structuré combinant plusieurs formations CLEAR FA Academy pour une certification complète en suivi-évaluation et gestion axée sur les résultats.",
                "credits_capitalisables": 12,
                "duree_totale_texte": "12 jours répartis sur 6 mois",
            },
        )
        if cree and formations:
            parcours.formations.set(formations[:3])
        self.stdout.write("  • Certifications OK")

    def creer_sur_mesure(self):
        domaines = [
            ("Suivi-évaluation institutionnel", "Mise en place de systèmes de suivi-évaluation au sein d'organisations publiques ou privées.", "🏛"),
            ("Gestion axée sur les résultats", "Renforcement de capacités en planification et pilotage par les résultats.", "🎯"),
            ("Évaluation d'impact", "Conception et mise en œuvre de dispositifs d'évaluation d'impact rigoureux.", "📊"),
            ("Genre et inclusion", "Intégration des dimensions de genre et d'inclusion dans les projets et évaluations.", "🤝"),
        ]
        for titre, description, icone in domaines:
            DomaineIntervention.objects.get_or_create(titre=titre, defaults={"description": description, "icone": icone})

        references = [
            ("Ministère du Plan — Côte d'Ivoire", 2023),
            ("UNICEF Sénégal", 2024),
            ("Réseau FEDERESO", 2022),
        ]
        for nom, annee in references:
            ReferenceClient.objects.get_or_create(
                nom_client=nom,
                defaults={"description": f"Accompagnement sur mesure réalisé pour {nom}.", "annee": annee},
            )
        self.stdout.write("  • Domaines et références (sur mesure) OK")

    def creer_temoignages(self):
        donnees = [
            ("Mariam Cissé", "Chargée de suivi-évaluation", "Ministère de l'Économie", "accueil",
             "La formation CLEAR FA m'a permis de structurer un véritable système de suivi-évaluation au sein de mon ministère."),
            ("Yao Kouassi", "Spécialiste GRD", "PNUD", "les_deux",
             "Des formateurs de très haut niveau et des outils immédiatement applicables sur le terrain."),
            ("Hervé Tossou", "Coordonnateur de programmes", "ActionAid", "alumni",
             "Le réseau Alumni CLEAR FA est une vraie communauté d'entraide entre professionnel·les de l'évaluation."),
            ("Nadia Traoré", "Responsable M&E", "Ministère de la Santé", "accueil",
             "Une approche pédagogique pratique et adaptée aux réalités de nos administrations."),
        ]
        for i, (nom, fonction, organisation, contexte, contenu) in enumerate(donnees, start=1):
            temoignage, cree = Temoignage.objects.get_or_create(
                nom=nom,
                defaults={"fonction": fonction, "organisation": organisation, "contexte": contexte, "contenu": contenu, "ordre": i},
            )
            if cree:
                fichier = image_placeholder(nom[0], taille=(200, 200), nom_fichier=f"temoignage-{i}.png")
                if fichier:
                    temoignage.photo.save(fichier.name, fichier, save=True)
        self.stdout.write("  • Témoignages OK")
