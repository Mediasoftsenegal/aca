"""
Génération d'un captcha visuel auto-hébergé (sans dépendance externe / sans
clé API). Le code est dessiné dans une image avec un léger bruit visuel pour
limiter la lecture automatique, puis comparé à la valeur stockée en session.
"""
import io
import random
import string

from PIL import Image, ImageDraw, ImageFilter, ImageFont

# Caractères sans ambiguïté visuelle (pas de 0/O, 1/I/L...)
CARACTERES_AUTORISES = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
LONGUEUR_CODE = 5


def generer_code(longueur=LONGUEUR_CODE):
    return "".join(random.choice(CARACTERES_AUTORISES) for _ in range(longueur))


def _charger_police(taille):
    try:
        return ImageFont.load_default(size=taille)
    except TypeError:
        # Anciennes versions de Pillow sans paramètre "size"
        return ImageFont.load_default()


def generer_image(code, largeur=170, hauteur=60):
    """Retourne les octets PNG d'une image représentant le code donné."""
    image = Image.new("RGB", (largeur, hauteur), color="#eef2f7")
    dessin = ImageDraw.Draw(image)

    # Lignes de bruit en arrière-plan
    for _ in range(5):
        couleur = tuple(random.randint(175, 210) for _ in range(3))
        dessin.line(
            [(random.randint(0, largeur), random.randint(0, hauteur)) for _ in range(2)],
            fill=couleur, width=2,
        )

    # Points de bruit
    for _ in range(70):
        couleur = tuple(random.randint(185, 215) for _ in range(3))
        dessin.point((random.randint(0, largeur), random.randint(0, hauteur)), fill=couleur)

    police = _charger_police(32)
    espace = largeur // (len(code) + 1)

    for i, caractere in enumerate(code):
        calque = Image.new("RGBA", (42, 52), (255, 255, 255, 0))
        calque_dessin = ImageDraw.Draw(calque)
        calque_dessin.text((6, 4), caractere, font=police, fill=(15, 42, 74, 255))
        angle = random.randint(-22, 22)
        calque = calque.rotate(angle, expand=True, resample=Image.BICUBIC)
        x = espace * (i + 1) - (calque.width // 2) + random.randint(-3, 3)
        y = (hauteur - calque.height) // 2 + random.randint(-4, 4)
        image.paste(calque, (x, y), calque)

    image = image.filter(ImageFilter.SMOOTH)
    tampon = io.BytesIO()
    image.save(tampon, format="PNG")
    return tampon.getvalue()
