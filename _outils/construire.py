# -*- coding: utf-8 -*-
"""Construit les pages du site Brikma Construction.

Lancer depuis le dossier du site :  python _outils/construire.py
Produit : index.html, secteurs/<secteur>/index.html, 404.html, sitemap.xml, robots.txt
Pour changer un texte : le modifier ici, puis relancer le script.
"""
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://brikmaconstruction.com"
TEL = "438-998-2220"
TEL_LINK = "+14389982220"
EMAIL = "brikma8500@gmail.com"
RBQ = "5804-2102-01"
FORM_ACTION = "https://formspree.io/f/mvzdyknz"
HERO_IMG = "images/accueil-chantier.jpg"

# ---------------------------------------------------------------- icônes
def icon(name):
    paths = {
        "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
        "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>',
        "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
        "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
        "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>',
        "check": '<path d="M20 6L9 17l-5-5"/>',
        "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/>',
        "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
        "home": '<path d="M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
        "store": '<path d="M3 9l1.5-5h15L21 9"/><path d="M4 9v11h16V9"/><path d="M3 9h18M9 20v-6h6v6"/>',
        "build": '<path d="M2 20h20"/><path d="M5 20V8l7-5 7 5v12"/><path d="M9 20v-6h6v6"/>',
        "plan": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/>',
        "expand": '<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>',
        "team": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
        "brick": '<rect x="2" y="4" width="20" height="16" rx="1"/><path d="M2 9.3h20M2 14.7h20M8 4v5.3M16 4v5.3M12 9.3v5.4M8 14.7V20M16 14.7V20"/>',
        "stone": '<path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/>',
        "trowel": '<path d="M3 21l7-7"/><path d="M9.5 14.5l5-5 5.5 5.5-5 5z"/><path d="M14.5 9.5L17 7"/>',
        "chimney": '<path d="M7 22V9h6v13M5 9h10M9 9V5h2v4"/><path d="M2 22h20"/><path d="M15 22v-6l5-3v9"/>',
        "joint": '<path d="M3 6h18M3 12h18M3 18h18"/><path d="M8 6v6M16 12v6"/>',
        "lintel": '<rect x="3" y="4" width="18" height="4" rx="1"/><path d="M6 8v12M18 8v12M6 20h12"/>',
        "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
        "arrow": '<path d="M7 17L17 7M8 7h9v9"/>',
        "bolt": '<path d="M13 2L3 14h9l-1 8 10-12h-9z"/>',
        "broom": '<path d="M14 4l6 6M4 20l7-7M9.5 11.5l3 3-4.5 5.5-6-1 1-6z"/>',
        "ruler": '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
        "star": '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/>',
    }
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + paths[name] + "</svg>")


def logo(base=""):
    return (f'<img src="{base}images/logo-embleme-160.png" alt="" width="71" height="80" class="logo-mark">'
            '<svg viewBox="0 0 170 48" role="img" aria-label="Brikma Construction">'
            '<text x="0" y="27" font-family="Archivo, Arial, sans-serif" font-weight="800" font-size="25" letter-spacing="1" fill="currentColor">BRIKMA</text>'
            '<text x="1" y="43" font-family="Inter, Arial, sans-serif" font-weight="600" font-size="10.5" letter-spacing="3.6" fill="currentColor" opacity=".7">CONSTRUCTION</text>'
            '</svg>')

# ---------------------------------------------------------------- secteurs
SECTEURS = [
    {
        "slug": "laval",
        "lieu": "à Laval",
        "nom": "Laval",
        "carte": "Notre base. Rénovation, agrandissement et maçonnerie partout à Laval.",
        "title": "Entrepreneur général à Laval — Rénovation et maçonnerie | Brikma Construction",
        "desc": "Entrepreneur général licencié RBQ à Laval : rénovation résidentielle et commerciale, agrandissement, construction et maçonnerie (brique, pierre, joints). Soumission gratuite.",
        "h1": "Entrepreneur général à Laval",
        "lead": "Brikma Construction est établie à Laval. Nous réalisons vos projets de rénovation, d'agrandissement et de maçonnerie dans tous les quartiers de l'île Jésus, avec un seul responsable du début à la fin.",
        "villes": ["Chomedey", "Sainte-Rose", "Vimont", "Auteuil", "Fabreville", "Laval-des-Rapides", "Pont-Viau", "Duvernay", "Sainte-Dorothée", "Laval-Ouest", "Saint-François"],
        "sections": [
            ("Rénovation résidentielle à Laval",
             "Cuisine, salle de bain, sous-sol, agrandissement ou rénovation complète : nous coordonnons tous les corps de métier et nous nous occupons des démarches auprès de la Ville de Laval quand un permis est requis."),
            ("Maçonnerie et façades",
             "Beaucoup de maisons et de plex lavallois ont des façades en brique qui demandent un rejointement, le remplacement de briques ou de linteaux. Notre division maçonnerie fait ces travaux elle-même, sans sous-traiter."),
            ("Commercial et multilogement",
             "Locaux commerciaux, bureaux et immeubles à logements : nous planifions les travaux pour limiter les interruptions pour vos locataires et vos clients."),
        ],
        "faq": [
            ("Faut-il un permis pour rénover à Laval ?", "Ça dépend des travaux. Un agrandissement, une modification de structure ou de façade demandent généralement un permis de la Ville de Laval. Nous vous disons quoi demander et nous préparons les documents avec vous."),
            ("Vous déplacez-vous pour la soumission ?", "Oui, la visite et la soumission sont gratuites et sans engagement partout à Laval."),
        ],
    },
    {
        "slug": "montreal",
        "lieu": "à Montréal",
        "nom": "Montréal",
        "carte": "Plex, condos et commerces : rénovation et maçonnerie dans les arrondissements.",
        "title": "Entrepreneur général à Montréal — Rénovation, plex et maçonnerie | Brikma Construction",
        "desc": "Rénovation de plex, condos et commerces à Montréal. Entrepreneur général licencié RBQ, maçonnerie de brique et de pierre, rejointement, linteaux. Soumission gratuite.",
        "h1": "Entrepreneur général à Montréal",
        "lead": "Duplex, triplex, condos et locaux commerciaux : nous rénovons à Montréal en tenant compte des règles de chaque arrondissement, des voisins et de l'accès souvent limité aux chantiers en ville.",
        "villes": ["Ahuntsic-Cartierville", "Villeray", "Rosemont", "Le Plateau-Mont-Royal", "Saint-Laurent", "Saint-Léonard", "Anjou", "Montréal-Nord", "Rivière-des-Prairies", "Mercier", "Verdun"],
        "sections": [
            ("Rénovation de plex",
             "Les plex montréalais ont leurs particularités : escaliers extérieurs, façades en brique, balcons et logements occupés pendant les travaux. Nous planifions par étapes pour que vos locataires restent chez eux quand c'est possible."),
            ("Maçonnerie de façade",
             "Rejointement, remplacement de briques éclatées, linteaux rouillés et parapets : notre division maçonnerie s'en occupe directement. Ce sont des travaux à faire avant que l'eau ne s'infiltre dans les murs."),
            ("Permis d'arrondissement",
             "À Montréal, chaque arrondissement a ses propres règles et délais de permis. Nous vous aidons à préparer la demande avant le début du chantier."),
        ],
        "faq": [
            ("Pouvez-vous faire des travaux dans un logement occupé ?", "Oui, nous planifions le chantier par étapes et nous protégeons les aires de vie. Nous en discutons avec vous lors de la visite."),
            ("Faites-vous les travaux de brique sur un triplex ?", "Oui. Rejointement, remplacement de briques, linteaux et solins font partie des travaux de notre division maçonnerie."),
        ],
    },
    {
        "slug": "ouest-de-montreal",
        "lieu": "dans l'Ouest-de-Montréal",
        "nom": "Ouest-de-Montréal",
        "carte": "Ouest-de-l'Île et Vaudreuil : agrandissements et mises à jour de maisons.",
        "title": "Entrepreneur général dans l'Ouest-de-Montréal — Rénovation | Brikma Construction",
        "desc": "Rénovation et agrandissement à Pointe-Claire, Dollard-des-Ormeaux, Kirkland, Beaconsfield, Pierrefonds et Vaudreuil. Entrepreneur général licencié RBQ, maçonnerie. Service en français et en anglais.",
        "h1": "Entrepreneur général dans l'Ouest-de-Montréal",
        "lead": "De Dorval à Vaudreuil, nous rénovons et agrandissons les maisons de l'Ouest-de-l'Île et de la région. Service en français et en anglais — we also serve English-speaking clients.",
        "villes": ["Dorval", "Pointe-Claire", "Dollard-des-Ormeaux", "Kirkland", "Beaconsfield", "Baie-D'Urfé", "Sainte-Anne-de-Bellevue", "Pierrefonds-Roxboro", "L'Île-Bizard", "Vaudreuil-Dorion", "Saint-Lazare"],
        "sections": [
            ("Mettre une maison à jour",
             "Plusieurs maisons du secteur datent des années 1950 à 1980. Nous refaisons cuisines, salles de bain et sous-sols, et nous améliorons l'isolation, les fenêtres et la façade pour une maison plus confortable et qui vaut plus cher."),
            ("Agrandissements",
             "Ajout d'un étage, d'une pièce ou d'un garage : nous gérons les plans, le permis de la municipalité et tous les corps de métier."),
            ("Brique et pierre",
             "Réparation de briques, rejointement, marches et murets en pierre : notre division maçonnerie s'en charge directement."),
        ],
        "faq": [
            ("Do you serve English-speaking clients?", "Yes. We provide quotes and follow-up in English or French, as you prefer."),
            ("Allez-vous jusqu'à Vaudreuil-Dorion et Saint-Lazare ?", "Oui, nous servons aussi Vaudreuil-Dorion, Saint-Lazare et les environs."),
        ],
    },
    {
        "slug": "rive-nord",
        "lieu": "sur la Rive-Nord",
        "nom": "Rive-Nord",
        "carte": "Basses-Laurentides : construction neuve, agrandissement et rénovation.",
        "title": "Entrepreneur général Rive-Nord — Saint-Jérôme, Mirabel, Blainville | Brikma Construction",
        "desc": "Construction neuve, agrandissement et rénovation sur la Rive-Nord : Saint-Jérôme, Mirabel, Blainville, Boisbriand, Saint-Eustache. Entrepreneur général licencié RBQ, maçonnerie. Soumission gratuite.",
        "h1": "Entrepreneur général sur la Rive-Nord",
        "lead": "Saint-Jérôme, Mirabel, Blainville et toutes les Basses-Laurentides : nous construisons, agrandissons et rénovons maisons et petits bâtiments commerciaux sur la Rive-Nord.",
        "villes": ["Saint-Jérôme", "Mirabel", "Blainville", "Boisbriand", "Sainte-Thérèse", "Rosemère", "Lorraine", "Saint-Eustache", "Deux-Montagnes", "Saint-Colomban", "Sainte-Anne-des-Plaines"],
        "sections": [
            ("Construction neuve et agrandissement",
             "Maison neuve sur votre terrain, agrandissement, garage : nous coordonnons le projet de A à Z, des plans au nettoyage final, en respectant les normes du Code de construction."),
            ("Petits bâtiments commerciaux",
             "Notre licence RBQ couvre aussi les petits bâtiments commerciaux et industriels. Un local, un atelier ou un entrepôt ? Parlons-en."),
            ("Rénovation et maçonnerie",
             "Rénovation intérieure, revêtement extérieur, brique, pierre et crépi de fondation : un seul entrepreneur pour toute la maison."),
        ],
        "faq": [
            ("Construisez-vous des maisons neuves sur la Rive-Nord ?", "Oui. Nous coordonnons la construction résidentielle neuve, des plans à la remise des clés. Contactez-nous avec l'adresse de votre terrain pour une première évaluation."),
            ("Quelles villes de la Rive-Nord servez-vous ?", "Saint-Jérôme, Mirabel, Blainville, Boisbriand, Sainte-Thérèse, Saint-Eustache, Saint-Colomban et les environs."),
        ],
    },
    {
        "slug": "lanaudiere",
        "lieu": "dans Lanaudière",
        "nom": "Lanaudière",
        "carte": "Terrebonne, Mascouche, Repentigny et le sud de Lanaudière.",
        "title": "Entrepreneur général Lanaudière — Terrebonne, Mascouche, Repentigny | Brikma Construction",
        "desc": "Rénovation, agrandissement, construction et maçonnerie à Terrebonne, Mascouche, Repentigny, L'Assomption et Saint-Lin–Laurentides. Entrepreneur général licencié RBQ. Soumission gratuite.",
        "h1": "Entrepreneur général dans Lanaudière",
        "lead": "De Terrebonne à Saint-Lin–Laurentides, nous rénovons, agrandissons et construisons dans le sud de Lanaudière, avec la même équipe et le même suivi qu'en ville.",
        "villes": ["Terrebonne", "Lachenaie", "La Plaine", "Mascouche", "Repentigny", "Charlemagne", "L'Assomption", "Saint-Lin–Laurentides", "Joliette", "Rawdon"],
        "sections": [
            ("Rénovation et agrandissement",
             "Sous-sol, cuisine, ajout d'une pièce ou d'un garage : nous prenons en charge tout le projet, y compris les démarches de permis avec votre municipalité."),
            ("Construction neuve",
             "Vous avez un terrain à Mascouche, Saint-Lin ou Rawdon ? Nous coordonnons la construction de votre maison, des plans à la livraison."),
            ("Maçonnerie",
             "Brique, pierre, crépi de fondation, cheminées et joints : notre division maçonnerie fait ces travaux directement."),
        ],
        "faq": [
            ("Allez-vous jusqu'à Joliette et Rawdon ?", "Oui. Nous servons principalement Terrebonne, Mascouche, Repentigny et L'Assomption, et nous allons plus loin dans Lanaudière selon le projet."),
            ("La soumission est-elle gratuite en dehors de Laval ?", "Oui, la visite et la soumission sont gratuites dans tous nos secteurs."),
        ],
    },
]

SERVICES_GENERAL = [
    ("home", "Rénovation résidentielle", "Cuisine, salle de bain, sous-sol, rénovation complète : tous les corps de métier coordonnés, livrés dans les délais et le budget."),
    ("store", "Rénovation commerciale", "Bureaux, commerces, multilogements. Des travaux planifiés pour limiter l'arrêt de vos activités."),
    ("build", "Construction neuve et agrandissement", "Maisons neuves, agrandissements, garages et petits bâtiments commerciaux, conformes au Code de construction."),
    ("plan", "Gestion de projet", "Plans, permis, échéancier, suivi de chantier et contrôle de la qualité. Un seul interlocuteur."),
    ("expand", "Rénovation extérieure", "Revêtement, fenêtres, portes, isolation et enveloppe du bâtiment pour la durabilité et la valeur."),
    ("team", "Coordination des sous-traitants", "Plomberie, électricité, ventilation, gypse, peinture : des spécialistes qualifiés, supervisés par nous."),
]
SERVICES_MACONNERIE = [
    ("brick", "Briquetage", "Pose et remplacement de briques, façades résidentielles et commerciales, mortier adapté au climat québécois."),
    ("stone", "Pierre naturelle", "Revêtements, entrées, marches et murets en pierre, sur mesure."),
    ("trowel", "Crépi et stucco", "Crépi de fondation, enduits et stucco, finis lisses ou texturés."),
    ("chimney", "Cheminées", "Construction, reconstruction et réfection de cheminées en brique, couronnement et solins."),
    ("joint", "Joints et rejointement", "Rejointement complet ou partiel pour arrêter les infiltrations d'eau."),
    ("lintel", "Linteaux et solins", "Remplacement de linteaux rouillés et pose de solins au-dessus des ouvertures."),
]

FAQ_ACCUEIL = [
    ("Qu'est-ce qu'un entrepreneur général et pourquoi choisir Brikma ?",
     "Un entrepreneur général coordonne tout le chantier : il engage, supervise et paie les sous-traitants (plombier, électricien, maçon…) et répond de la qualité finale. Avec Brikma, vous avez un seul interlocuteur pour tout votre projet, et notre propre division maçonnerie."),
    ("Êtes-vous licenciés RBQ et assurés ?",
     f"Oui. Brikma Construction détient la licence RBQ {RBQ} et une assurance responsabilité civile. Vous pouvez vérifier notre licence sur le site de la Régie du bâtiment du Québec."),
    ("La soumission est-elle vraiment gratuite ?",
     "Oui. La visite et la soumission sont gratuites et sans engagement. Nous venons voir les travaux et vous remettons un prix détaillé."),
    ("Dans quelles régions travaillez-vous ?",
     "Laval, Montréal, l'Ouest-de-Montréal (jusqu'à Vaudreuil), la Rive-Nord (Saint-Jérôme, Mirabel, Blainville…) et Lanaudière (Terrebonne, Mascouche, Repentigny…)."),
    ("Combien de temps durent les travaux ?",
     "Ça dépend du projet : un rejointement partiel peut se faire en un ou deux jours, une rénovation complète prend plusieurs semaines. Le délai prévu est toujours écrit dans la soumission."),
    ("Garantissez-vous vos travaux ?",
     "Oui. Si un défaut d'exécution est lié à notre travail, nous revenons le corriger sans frais. Les conditions de garantie sont écrites dans votre contrat."),
]

PROCESS = [
    ("Premier contact", "Appelez-nous ou remplissez le formulaire. Nous répondons en 24 heures ouvrables."),
    ("Visite sur place", "Nous voyons les travaux, prenons les mesures et répondons à vos questions."),
    ("Soumission détaillée", "Un prix clair, poste par poste, avec l'échéancier prévu. Gratuit et sans engagement."),
    ("Réalisation", "Travaux soignés, chantier propre et suivi régulier jusqu'à la remise des clés."),
]

SECTEUR_PHOTO = {"laval": "mur-brique-arriere-apres", "montreal": "restauration-pierre-fenetre",
                 "ouest-de-montreal": "pose-brique-neuve", "rive-nord": "pose-pierre-maison-neuve",
                 "lanaudiere": "refection-mur-brique-echafaudage"}

# ---------------------------------------------------------------- morceaux communs
def head(title, desc, path, base, extra_ld):
    url = SITE + path
    lds = "\n".join(
        '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, indent=1) + "</script>"
        for ld in extra_ld)
    return f"""<!DOCTYPE html>
<html lang="fr-CA">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_CA">
<meta property="og:site_name" content="Brikma Construction">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/partage.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#17212b">
<link rel="icon" href="{base}images/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{base}images/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}css/style.css?v=3">
{lds}
</head>"""


def business_ld():
    return {
        "@context": "https://schema.org",
        "@type": "GeneralContractor",
        "@id": SITE + "/#entreprise",
        "name": "Brikma Construction",
        "description": "Entrepreneur général licencié RBQ : rénovation résidentielle et commerciale, construction neuve, agrandissement et maçonnerie.",
        "url": SITE + "/",
        "logo": SITE + "/images/logo-embleme.png",
        "telephone": "+1-438-998-2220",
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": "Laval", "addressRegion": "QC", "addressCountry": "CA"},
        "areaServed": [{"@type": "Place", "name": n} for n in
                       ["Laval", "Montréal", "Ouest-de-Montréal", "Vaudreuil-Dorion", "Rive-Nord", "Saint-Jérôme", "Mirabel",
                        "Blainville", "Lanaudière", "Terrebonne", "Mascouche", "Repentigny"]],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "18:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "14:00"},
        ],
        "priceRange": "$$",
        "identifier": {"@type": "PropertyValue", "name": "Licence RBQ", "value": RBQ},
        "knowsLanguage": ["fr", "en"],
    }


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def header(base, current=""):
    home = base or "./"
    def nav_link(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    links = [
        (f"{base}#services", "Services", "services"),
        (f"{base}#realisations", "Réalisations", "realisations"),
        (f"{base}#secteurs", "Secteurs", "secteurs"),
        (f"{base}#faq", "FAQ", "faq"),
        (f"{base}#contact", "Contact", "contact"),
    ]
    nav = "\n      ".join(nav_link(*l) for l in links)
    mob = "\n  ".join(f'<a href="{h}">{t}</a>' for h, t, _ in links)
    return f"""<body data-base="{base}">
<a class="sr-only" href="#contenu">Aller au contenu</a>
<div class="topbar">
  <div class="container topbar-inner">
    <span class="topbar-item">{icon("clock")} Lun – ven : 7 h à 18 h · Sam : 8 h à 14 h</span>
    <span class="topbar-item topbar-zones">{icon("pin")} Laval · Montréal · Ouest-de-Montréal · Rive-Nord · Lanaudière</span>
  </div>
</div>
<header class="site-header">
  <div class="container header-inner">
    <a href="{home}" class="logo" aria-label="Brikma Construction — accueil">{logo(base)}</a>
    <nav class="nav" aria-label="Navigation principale">
      {nav}
    </nav>
    <a href="tel:{TEL_LINK}" class="btn btn-primary header-cta">{icon("phone")} {TEL}</a>
    <button class="nav-toggle" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="mobile-nav">{icon("menu")}</button>
  </div>
</header>
<div id="mobile-nav" class="mobile-nav" role="dialog" aria-modal="true" aria-label="Menu">
  <button class="mobile-nav-close" aria-label="Fermer le menu">&times;</button>
  {mob}
  <a href="tel:{TEL_LINK}" class="btn btn-primary">{icon("phone")} {TEL}</a>
</div>
<main id="contenu">"""


def footer(base):
    zones = "\n          ".join(f'<li><a href="{base}secteurs/{s["slug"]}/">{s["nom"]}</a></li>' for s in SECTEURS)
    return f"""</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a href="{base or './'}" class="logo" aria-label="Brikma Construction — accueil">{logo(base)}</a>
        <p>Entrepreneur général licencié RBQ. Rénovation résidentielle et commerciale, construction neuve, agrandissement et maçonnerie spécialisée.</p>
      </div>
      <div>
        <h4>Secteurs</h4>
        <ul>
          {zones}
        </ul>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
          <li><a href="{base}#services">Rénovation résidentielle</a></li>
          <li><a href="{base}#services">Rénovation commerciale</a></li>
          <li><a href="{base}#services">Construction neuve</a></li>
          <li><a href="{base}#services">Maçonnerie</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:{TEL_LINK}">{TEL}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Lun – ven : 7 h à 18 h</li>
          <li>Sam : 8 h à 14 h</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>{date.today().year}</span> Brikma Construction inc.</span>
      <span>Licence RBQ : {RBQ}</span>
    </div>
  </div>
</footer>
<div class="call-bar">
  <a href="tel:{TEL_LINK}" class="btn btn-ghost">{icon("phone")} Appeler</a>
  <a href="{base}#contact" class="btn btn-primary">Soumission</a>
</div>
<div id="lightbox" class="lightbox" role="dialog" aria-modal="true" aria-label="Photo ou vidéo agrandie">
  <button class="lightbox-close" aria-label="Fermer">&times;</button>
  <div class="lightbox-content"></div>
</div>
<script src="{base}js/realisations.js?v=3"></script>
<script src="{base}js/main.js?v=3" defer></script>
</body>
</html>
"""


def media_section(secteur=None, titre="Nos chantiers en photos et en vidéos", sous=None):
    data = f' data-secteur="{secteur}"' if secteur else ""
    sous = sous or "Des photos et des vidéos de nos chantiers : avant, pendant et après les travaux."
    return f"""<section id="realisations" class="light">
  <div class="container">
    <div class="section-head center reveal">
      <span class="pill">Réalisations</span>
      <h2>{titre}</h2>
      <p>{sous}</p>
    </div>
    <div class="filters" role="group" aria-label="Filtrer les réalisations">
      <button class="filter-btn" data-filter="all" aria-pressed="true">Tout</button>
      <button class="filter-btn" data-filter="photo" aria-pressed="false">Photos</button>
      <button class="filter-btn" data-filter="video" aria-pressed="false">Vidéos</button>
    </div>
    <div class="media-grid" data-media-grid{data} data-max="9"></div>
  </div>
</section>"""


def contact_section():
    options = ["Rénovation résidentielle", "Rénovation commerciale", "Construction neuve ou agrandissement",
               "Petit bâtiment commercial", "Briquetage / maçonnerie", "Pierre ou crépi", "Cheminée, joints ou linteaux", "Autre"]
    opts = "\n              ".join(f"<option>{o}</option>" for o in options)
    return f"""<section id="contact">
  <div class="container"><div class="contact-wrap"><div class="contact-grid">
    <div class="reveal">
      <span class="pill pill-dark">Nous joindre</span>
      <h2>Parlons de votre projet</h2>
      <p class="lead">Remplissez le formulaire ou appelez-nous. Nous répondons en 24 heures ouvrables et la soumission sur place est gratuite.</p>
      <ul class="contact-list">
        <li><span class="round-icon">{icon("phone")}</span><div><strong>Téléphone</strong><a href="tel:{TEL_LINK}">{TEL}</a></div></li>
        <li><span class="round-icon">{icon("mail")}</span><div><strong>Courriel</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><span class="round-icon">{icon("pin")}</span><div><strong>Secteurs</strong><span>Laval · Montréal · Ouest-de-Montréal · Rive-Nord · Lanaudière</span></div></li>
        <li><span class="round-icon">{icon("clock")}</span><div><strong>Heures</strong><span>Lun – ven : 7 h à 18 h · Sam : 8 h à 14 h</span></div></li>
      </ul>
    </div>
    <div class="form-card reveal">
      <h3>Demander une soumission</h3>
      <p class="form-sub">Gratuit · Sans engagement · Réponse en 24 h ouvrables</p>
      <form id="contact-form" action="{FORM_ACTION}" method="POST" novalidate>
        <input type="hidden" name="_subject" value="Nouvelle demande de soumission — site web">
        <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">
        <div class="form-row">
          <div class="field"><label for="f-prenom">Prénom *</label><input id="f-prenom" name="prenom" autocomplete="given-name" required></div>
          <div class="field"><label for="f-nom">Nom *</label><input id="f-nom" name="nom" autocomplete="family-name" required></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="f-email">Courriel *</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-tel">Téléphone</label><input id="f-tel" name="telephone" type="tel" autocomplete="tel"></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="f-ville">Ville des travaux</label><input id="f-ville" name="ville" autocomplete="address-level2"></div>
          <div class="field"><label for="f-service">Type de projet</label>
            <select id="f-service" name="service">
              <option value="">Choisir…</option>
              {opts}
            </select>
          </div>
        </div>
        <div class="field"><label for="f-message">Décrivez votre projet *</label><textarea id="f-message" name="message" required placeholder="Type de travaux, dimensions approximatives, échéancier souhaité…"></textarea></div>
        <button type="submit" class="btn btn-primary">Envoyer ma demande</button>
        <div class="form-msg ok" role="status">Merci ! Nous vous répondons en 24 heures ouvrables.</div>
        <div class="form-msg err" role="alert">L'envoi n'a pas fonctionné. Appelez-nous au {TEL}.</div>
        <p class="form-legal">Vos coordonnées servent seulement à répondre à votre demande.</p>
      </form>
    </div>
  </div></div></div>
</section>"""


def zones_section(base, exclude=None):
    cards = "\n      ".join(
        f'<a class="zone-card reveal" href="{base}secteurs/{s["slug"]}/"><span class="round-icon">{icon("pin")}</span><h3>{s["nom"]}</h3><p>{s["carte"]}</p><span class="more">Voir le secteur →</span></a>'
        for s in SECTEURS if s["slug"] != exclude)
    return f"""<section id="secteurs" class="cream">
  <div class="container">
    <div class="section-head center reveal">
      <span class="pill">Secteurs desservis</span>
      <h2>{"Nous travaillons aussi dans ces secteurs" if exclude else "Du Grand Montréal à Lanaudière"}</h2>
      <p>Une même équipe et un même suivi, que votre projet soit en ville ou en banlieue.</p>
    </div>
    <div class="zones-grid">
      {cards}
    </div>
  </div>
</section>"""


def faq_block(faq, titre="Questions fréquentes"):
    items = "\n        ".join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    return f"""<section id="faq">
  <div class="container faq-grid">
    <div class="section-head reveal">
      <span class="pill">FAQ</span>
      <h2>{titre}</h2>
      <p>Une autre question ? Appelez-nous au <a href="tel:{TEL_LINK}">{TEL}</a>.</p>
    </div>
    <div class="faq-list reveal">
        {items}
    </div>
  </div>
</section>"""


def service_cards(items):
    return "\n        ".join(
        f'<article class="service-card reveal"><div class="service-icon">{icon(i)}</div><h4>{t}</h4><p>{d}</p></article>'
        for i, t, d in items)


# ---------------------------------------------------------------- pages
SERVICES_PHOTO = [
    ("home", "Rénovation résidentielle et commerciale", "Cuisines, salles de bain, sous-sols, locaux commerciaux : nous gérons tout le chantier.", "cloisons-acier"),
    ("build", "Construction neuve et agrandissement", "Maisons, agrandissements, garages et petits bâtiments commerciaux, conformes au Code.", "mur-blocs-beton"),
    ("brick", "Briquetage", "Pose et remplacement de brique, façades complètes, mortier adapté à notre climat.", "pose-brique-neuve"),
    ("stone", "Pierre naturelle et de taille", "Restauration, ancrages, corniches, parements et murets en pierre.", "reparation-pierre-ancrages"),
    ("joint", "Joints et rejointoiement", "Rejointoiement complet ou partiel pour arrêter les infiltrations d'eau.", "rejointoiement-mur-brique"),
    ("lintel", "Linteaux, cheminées et solins", "Linteaux rouillés, cheminées, couronnements et solins remplacés dans les règles.", "remplacement-linteau-brique"),
]
SERVICES_AUSSI = [("plan", "Gestion de projet"), ("team", "Coordination des sous-traitants"), ("expand", "Rénovation extérieure"),
                  ("trowel", "Crépi et stucco"), ("chimney", "Cheminées"), ("store", "Petits bâtiments commerciaux")]


def page_accueil():
    base = ""
    title = "Brikma Construction — Entrepreneur général à Laval, Montréal et Rive-Nord | Licence RBQ"
    desc = ("Entrepreneur général licencié RBQ : rénovation résidentielle et commerciale, construction neuve, agrandissement "
            "et maçonnerie à Laval, Montréal, l'Ouest-de-Montréal, la Rive-Nord et Lanaudière. Soumission gratuite.")
    steps = "\n        ".join(f'<li class="step reveal"><div><h3>{t}</h3><p>{d}</p></div></li>' for t, d in PROCESS)
    svc = "\n      ".join(
        f'''<article class="svc-card reveal"><img src="images/realisations/{ph}-min.jpg" alt="{t} — Brikma Construction" loading="lazy">
        <div class="svc-body"><span class="round-icon">{icon(i)}</span><h3>{t}</h3><p>{d}</p><a class="more" href="#contact">Demander un prix {icon("arrow")}</a></div></article>'''
        for i, t, d, ph in SERVICES_PHOTO)
    aussi = "".join(f"<li>{icon(i)} {t}</li>" for i, t in SERVICES_AUSSI)
    checks = "".join(f"<li>{icon('check')} {t}</li>" for t in
                     ["Visite gratuite sur place", "Prix détaillé poste par poste", "Échéancier écrit",
                      "Chantier propre chaque jour", "Suivi régulier", "Travaux garantis"])
    return head(title, desc, "/", base, [business_ld(), faq_ld(FAQ_ACCUEIL)]) + header(base) + f"""
<section class="hero">
  <div class="hero-photo"><img src="images/realisations/restauration-pierre-echafaudage.jpg" alt="Restauration de maçonnerie de pierre par Brikma Construction" width="1200" height="1600" fetchpriority="high"></div>
  <div class="container">
    <div class="hero-inner">
      <span class="badge-offer"><span>Gratuit</span> Visite et soumission</span>
      <h1>Entrepreneur général et <em>maçonnerie</em> dans le Grand Montréal</h1>
      <p class="hero-lead">Rénovation résidentielle et commerciale, construction neuve, agrandissement, brique et pierre. Un seul responsable, du premier appel à la remise des clés.</p>
      <div class="hero-actions">
        <a href="tel:{TEL_LINK}" class="btn btn-primary">{icon("phone")} Appelez : {TEL}</a>
        <a href="#contact" class="btn btn-light">{icon("doc")} Soumission en ligne</a>
      </div>
      <ul class="hero-proof">
        <li>{icon("check")} Licence RBQ {RBQ}</li>
        <li>{icon("check")} Travaux assurés</li>
        <li>{icon("check")} Français et anglais</li>
      </ul>
    </div>
    <div class="promo-row">
      <a class="promo promo-red reveal" href="#contact"><span class="promo-icon">{icon("doc")}</span><h3>Soumission gratuite</h3><p>Nous venons voir les travaux et vous remettons un prix détaillé, sans engagement.</p><strong>Réponse en 24 h</strong></a>
      <a class="promo promo-yellow reveal" href="#services"><span class="promo-icon">{icon("brick")}</span><h3>Division maçonnerie</h3><p>Brique, pierre, joints, linteaux et cheminées faits par notre propre équipe.</p><strong>Pas de sous-traitant</strong></a>
    </div>
  </div>
</section>

<section id="a-propos">
  <div class="container">
    <div class="about-grid">
      <div class="about-box reveal">
        <div><div class="big">RBQ</div><strong>Entrepreneur général licencié</strong></div>
        <p>Licence {RBQ}. Assuré, et vérifiable sur le site de la Régie du bâtiment du Québec.</p>
      </div>
      <div class="about-text reveal">
        <span class="pill">À propos</span>
        <h2 style="margin-top:18px">Brikma Construction gère votre projet de A à Z et fait elle-même la maçonnerie.</h2>
        <p>Établis à Laval, nous travaillons pour les propriétaires, les gestionnaires d'immeubles et les commerces de Montréal, de la Rive-Nord, de l'Ouest-de-Montréal et de Lanaudière. Prix clair, communication honnête et travail soigné sur chaque chantier.</p>
      </div>
    </div>
    <div class="about-bottom">
      <div class="about-photo reveal"><img src="images/realisations/mur-brique-arriere-apres-min.jpg" alt="Mur de brique arrière refait par Brikma Construction" loading="lazy"></div>
      <div class="feature reveal"><span class="round-icon">{icon("doc")}</span><h3>Prix détaillé</h3><p>Une soumission poste par poste, sans surprise : vous savez ce que vous payez.</p></div>
      <div class="feature reveal"><span class="round-icon">{icon("bolt")}</span><h3>Rapide et fiable</h3><p>Réponse en 24 heures ouvrables et échéancier écrit dès la soumission.</p></div>
    </div>
  </div>
</section>

<section id="services" class="cream">
  <div class="container">
    <div class="section-head center reveal">
      <span class="pill">Nos services</span>
      <h2>Rénovation, construction et maçonnerie</h2>
      <p>Un entrepreneur général avec sa propre division maçonnerie.</p>
    </div>
    <div class="svc-grid">
      {svc}
    </div>
    <ul class="svc-also" aria-label="Autres services">{aussi}</ul>
  </div>
</section>

<section id="pourquoi">
  <div class="container">
    <div class="why-box reveal">
      <div class="why-head">
        <div><span class="pill pill-dark">Pourquoi Brikma</span><h2>Pourquoi choisir Brikma Construction</h2></div>
        <p>Un entrepreneur licencié, joignable et transparent, pour vos travaux résidentiels et commerciaux.</p>
      </div>
      <div class="stats">
        <div class="stat"><div class="num">RBQ</div><span>Licencié et assuré</span><small>{RBQ}</small></div>
        <div class="stat"><div class="num">24<em>h</em></div><span>Réponse rapide</span><small>Jours ouvrables</small></div>
        <div class="stat"><div class="num">5</div><span>Régions desservies</span><small>Du Grand Montréal à Lanaudière</small></div>
        <div class="stat"><div class="num">FR<em>/</em>EN</div><span>Service bilingue</span><small>Français et anglais</small></div>
      </div>
    </div>
    <div class="why-photo reveal">
      <img src="images/realisations/remplacement-pierres-corniche.jpg" alt="Remplacement de pierres sous une corniche" loading="lazy">
      <div class="why-cards">
        <div class="why-card"><span class="round-icon">{icon("user")}</span><h3>Un seul responsable</h3><p>Un interlocuteur du début à la fin.</p></div>
        <div class="why-card"><span class="round-icon">{icon("shield")}</span><h3>Travail garanti</h3><p>Un défaut lié à notre travail ? Nous revenons le corriger.</p></div>
        <div class="why-card"><span class="round-icon">{icon("broom")}</span><h3>Chantier propre</h3><p>Nous protégeons et nettoyons chaque jour.</p></div>
      </div>
    </div>
  </div>
</section>

{media_section()}

<section id="processus">
  <div class="container">
    <div class="approach-photo reveal"><img src="images/realisations/demontage-parement-pierre.jpg" alt="Démontage d'un parement de pierre" loading="lazy"></div>
    <div class="approach-grid">
      <div class="reveal">
        <span class="pill">Notre façon de faire</span>
        <h2 style="margin-top:18px">Plus qu'un entrepreneur : un service complet, du premier appel à la fin des travaux</h2>
        <p>Nous combinons gestion de projet, équipe de maçonnerie et sous-traitants qualifiés pour que chaque projet dure.</p>
        <ul class="checks">{checks}</ul>
        <a href="#contact" class="btn btn-primary">Obtenir une soumission gratuite</a>
      </div>
      <ol class="steps">
        {steps}
      </ol>
    </div>
  </div>
</section>

<div class="band">
  <div class="container band-inner">
    <div>
      <h2>Vous avez travaillé avec nous ?</h2>
      <p>Votre avis aide d'autres propriétaires à choisir leur entrepreneur. Écrivez-nous en quelques mots.</p>
    </div>
    <a href="mailto:{EMAIL}?subject=Mon%20avis%20sur%20Brikma%20Construction" class="btn btn-ghost">{icon("star")} Donner mon avis</a>
  </div>
</div>

{zones_section(base)}

{faq_block(FAQ_ACCUEIL)}

{contact_section()}
""" + footer(base)


def page_secteur(s):
    base = "../../"
    path = f"/secteurs/{s['slug']}/"
    villes = "".join(f"<li>{v}</li>" for v in s["villes"])
    photo = SECTEUR_PHOTO.get(s["slug"], "mur-brique-arriere-apres")
    prose = "\n        ".join(f"<h2>{t}</h2>\n        <p>{p}</p>" for t, p in s["sections"])
    general = ", ".join(t.lower() for _, t, _ in SERVICES_GENERAL[:4])
    breadcrumb_ld = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": s["nom"], "item": SITE + path},
        ]}
    service_ld = {
        "@context": "https://schema.org", "@type": "Service",
        "name": f"Entrepreneur général — {s['nom']}",
        "serviceType": "Rénovation, construction et maçonnerie",
        "provider": {"@id": SITE + "/#entreprise"},
        "areaServed": [{"@type": "Place", "name": v} for v in [s["nom"]] + s["villes"]],
    }
    return head(s["title"], s["desc"], path, base, [business_ld(), service_ld, breadcrumb_ld, faq_ld(s["faq"])]) + header(base) + f"""
<section class="page-hero">
  <div class="hero-photo"><img src="{base}images/realisations/{photo}.jpg" alt="Chantier de Brikma Construction" fetchpriority="high"></div>
  <div class="container"><div class="page-hero-inner">
    <div class="breadcrumb"><a href="{base}">Accueil</a> › {s["nom"]}</div>
    <span class="badge-offer"><span>Gratuit</span> Visite et soumission</span>
    <h1>{s["h1"]}</h1>
    <p class="hero-lead">{s["lead"]}</p>
    <div class="hero-actions">
      <a href="tel:{TEL_LINK}" class="btn btn-primary">{icon("phone")} Appelez : {TEL}</a>
      <a href="#contact" class="btn btn-light">{icon("doc")} Soumission en ligne</a>
    </div>
    <ul class="cities" aria-label="Villes et quartiers desservis">{villes}</ul>
  </div></div>
</section>

<section>
  <div class="container prose-grid">
    <div class="prose reveal">
        {prose}
        <h2>Tous nos services {s["lieu"]}</h2>
        <ul>
          <li>{icon("check")} {general.capitalize()}</li>
          <li>{icon("check")} Rénovation extérieure : revêtement, fenêtres, portes, isolation</li>
          <li>{icon("check")} Maçonnerie : briquetage, pierre, crépi, cheminées, joints, linteaux</li>
        </ul>
    </div>
    <aside class="side-card reveal">
      <h3>Un projet {s["lieu"]} ?</h3>
      <p>Visite et soumission gratuites. Licence RBQ {RBQ}.</p>
      <a href="#contact" class="btn btn-primary">Demander une soumission</a>
      <a href="tel:{TEL_LINK}" class="btn btn-ghost">{icon("phone")} {TEL}</a>
    </aside>
  </div>
</section>

{media_section(s["slug"], titre=f"Nos chantiers", sous=f"Photos et vidéos de nos travaux {s['lieu']} et dans les environs.")}

<div class="cream">{faq_block(s["faq"], titre=f"Questions sur nos travaux {s['lieu']}")}</div>

{zones_section(base, exclude=s["slug"]).replace('class="cream"', '', 1)}

{contact_section()}
""" + footer(base)


def page_404():
    base = "/"
    return head("Page introuvable | Brikma Construction", "Cette page n'existe pas.", "/404", base, []).replace(
        '<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">') + header(base) + f"""
<section class="page-hero">
  <div class="container"><div class="page-hero-inner" style="padding-top:72px">
    <span class="pill pill-dark">Erreur 404</span>
    <h1>Cette page n'existe pas.</h1>
    <p class="hero-lead">Le lien est peut-être ancien. Revenez à l'accueil ou appelez-nous.</p>
    <div class="hero-actions">
      <a href="/" class="btn btn-primary">Retour à l'accueil</a>
      <a href="tel:{TEL_LINK}" class="btn btn-light">{icon("phone")} {TEL}</a>
    </div>
  </div></div>
</section>
""" + footer(base)


def write(rel, text):
    full = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("écrit :", rel)


def main():
    write("index.html", page_accueil())
    for s in SECTEURS:
        write(f"secteurs/{s['slug']}/index.html", page_secteur(s))
    write("404.html", page_404())
    today = date.today().isoformat()
    urls = ["/"] + [f"/secteurs/{s['slug']}/" for s in SECTEURS]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /_outils/\n\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    main()
