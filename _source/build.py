# -*- coding: utf-8 -*-
"""Génère les pages statiques du site fictif « La Confidence ».
Usage : python _source/build.py   (depuis le dossier site/)"""
import json, random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- Données (fictives)
P = {
 "litchi": dict(
   nom="Litchi", titre="Confiture de litchi", prix=7.90, poids=250, fruit=62, sucre=57,
   c1="#ff6f8d", c2="#d52e63", pale="#ffe3e6", jam="#f7a3ae",
   humeur="La voyageuse", accroche="Un parfum de rose qui n'ose pas le dire.",
   texte="Des litchis de La Réunion, pelés et dénoyautés à la main, cuits peu de temps avec un filet de citron vert.",
   compas=(78, 28, 62), saison="Novembre à janvier",
   origine="La Réunion", variete="Kwaï Mi", producteur="Verger Payet (exemple)", commune="Saint-Benoît", recolte="Décembre 2025",
   lot="LT-2512-03", cuisson="12 décembre 2025", pots=186,
   accords=["Fromage blanc ou yaourt à la grecque", "Crêpes encore tièdes", "Un fromage de chèvre frais"],
   recette=("Verrine litchi-coco", "Alternez crème de coco, biscuit émietté et une cuillère de confiture. Dix minutes au frais."),
   title="Confiture de litchi artisanale de La Réunion", desc="Confiture de litchi cuite en petites quantités : 62 g de fruits pour 100 g, origine La Réunion, pot de 250 g. Date de livraison annoncée."),
 "mirabelle": dict(
   nom="Mirabelle", titre="Confiture de mirabelle", prix=6.90, poids=250, fruit=65, sucre=56,
   c1="#ffc53d", c2="#ee8a0c", pale="#fff0c7", jam="#f5ab28",
   humeur="La solaire", accroche="Un après-midi d'août qu'on garde pour janvier.",
   texte="Des mirabelles de Lorraine cueillies très mûres, gardées en quartiers pour qu'on les sente sous la dent.",
   compas=(84, 22, 48), saison="Août à septembre",
   origine="Lorraine", variete="Mirabelle de Nancy", producteur="Ferme des Trois Rangs (exemple)", commune="Hattonchâtel (Meuse)", recolte="Août 2026",
   lot="MB-2608-11", cuisson="24 août 2026", pots=240,
   accords=["Une tartine de pain au levain", "Un comté jeune", "Le fond d'une tarte amandine"],
   recette=("Tarte express mirabelle-amande", "Pâte sablée, crème d'amande, puis quatre cuillères de confiture après cuisson."),
   title="Confiture de mirabelle de Lorraine artisanale", desc="Confiture de mirabelle de Lorraine avec 65 g de fruits pour 100 g, en quartiers, cuite en petites quantités. Pot de 250 g, origine et lot indiqués."),
 "groseille": dict(
   nom="Groseille", titre="Confiture de groseille", prix=6.50, poids=250, fruit=58, sucre=58,
   c1="#f0353f", c2="#9c0d2b", pale="#ffdcd6", jam="#c4142f",
   humeur="La piquante", accroche="Elle réveille avant le café.",
   texte="Des groseilles rouges égrappées, pressées puis cuites vite : une texture lisse, brillante et franchement acidulée.",
   compas=(34, 86, 14), saison="Juin à juillet",
   origine="Val de Loire", variete="Jonkheer van Tets", producteur="Les Jardins d'Aubin (exemple)", commune="Brissac (Maine-et-Loire)", recolte="Juillet 2026",
   lot="GR-2607-07", cuisson="9 juillet 2026", pots=212,
   accords=["Du beurre demi-sel sur une brioche", "Des sablés", "Une sauce pour magret"],
   recette=("Sablés miroir", "Deux sablés, une couche de confiture au milieu, un peu de sucre glace. À partager, ou pas."),
   title="Confiture de groseille artisanale acidulée", desc="Confiture de groseille du Val de Loire : lisse, acidulée, 58 g de fruits pour 100 g. Cuite en petites quantités, pot de 250 g, lot traçable."),
}
ORDRE = ["litchi", "mirabelle", "groseille"]

def eur(v): return f"{v:,.2f}".replace(".", ",") + " €"
def kilo(p): return eur(p["prix"] * 1000 / p["poids"]) + " le kilo"
def tartine(p): return eur(p["prix"] / (p["poids"] / 20))  # 20 g par tartine

# ---------------------------------------------------------------- Dessins
def fruit(k, cls="fruit"):
    p = P[k]; r = random.Random(k)
    if k == "litchi":
        pts = "".join(f'<circle cx="{50+x:.1f}" cy="{54+y:.1f}" r="{r.uniform(2,3.4):.1f}"/>'
                      for x, y in ((r.uniform(-30,30), r.uniform(-30,30)) for _ in range(90)) if x*x+y*y < 900)
        body = f'<circle cx="50" cy="54" r="34" fill="{p["c2"]}"/><g fill="{p["c1"]}">{pts}</g><path d="M50 21C50 12 56 8 64 7" fill="none" stroke="#6d4a2a" stroke-width="4" stroke-linecap="round"/><path d="M54 12C62 2 78 4 84 10C76 20 62 21 54 12Z" fill="#3f7d4e"/>'
    elif k == "mirabelle":
        pts = "".join(f'<circle cx="{50+x:.1f}" cy="{56+y:.1f}" r="{r.uniform(.8,1.8):.1f}"/>'
                      for x, y in ((r.uniform(-24,26), r.uniform(-6,30)) for _ in range(30)) if x*x+y*y < 800)
        body = f'<ellipse cx="50" cy="56" rx="31" ry="34" fill="{p["c1"]}"/><path d="M50 23C38 40 38 72 50 90" fill="none" stroke="{p["c2"]}" stroke-width="2.5" opacity=".55"/><g fill="#c2410c" opacity=".55">{pts}</g><ellipse cx="38" cy="42" rx="7" ry="11" fill="#fff" opacity=".35" transform="rotate(32 38 42)"/><path d="M50 23C50 15 54 9 60 6" fill="none" stroke="#6d4a2a" stroke-width="3.5" stroke-linecap="round"/><path d="M52 16C40 2 22 8 18 16C28 26 44 26 52 16Z" fill="#3f7d4e"/>'
    else:
        berries = [(40,36,12),(62,42,12),(48,55,13),(68,64,11),(36,68,12),(55,77,12),(46,90,9)]
        body = '<path d="M50 6C52 30 58 60 48 88" fill="none" stroke="#5b7f3a" stroke-width="3.5" stroke-linecap="round"/>' + "".join(
            f'<circle cx="{x}" cy="{y}" r="{s}" fill="{p["c1"]}"/><circle cx="{x}" cy="{y}" r="{s}" fill="{p["c2"]}" opacity=".35"/><circle cx="{x-s*.35:.1f}" cy="{y-s*.35:.1f}" r="{s*.26:.1f}" fill="#fff" opacity=".8"/>' for x, y, s in berries)
    return f'<svg class="{cls}" viewBox="0 0 100 100" aria-hidden="true">{body}</svg>'

def photo(k):
    for ext in ("webp", "png", "jpg", "jpeg"):
        if (OUT / "assets" / "photos" / f"{k}.{ext}").exists():
            return f"assets/photos/{k}.{ext}"

def pot(k, cls="pot", uid="", dessin=False):
    p = P[k]; i = f"{k}{uid}"
    src = None if dessin else photo(k)
    if src:
        return f'<img class="{cls} photo ph-{k}" src="{src}" alt="Pot de {p["titre"].lower()} La Confidence" width="1200" height="1200">'
    n = ORDRE.index(k) + 1
    glace = "M58 66H162C164 82 194 84 194 116V232C194 254 180 266 158 266H62C40 266 26 254 26 232V116C26 84 56 82 58 66Z"
    morceaux = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(46,112,9),(176,128,7),(40,206,6),(182,224,11),(58,250,8),(150,254,6),(178,180,5)])
    dedans = fruit(k, "in").split(">", 1)[1].rsplit("</svg>", 1)[0]
    return f'<svg class="{cls}" viewBox="0 0 220 280" role="img" aria-label="Pot de {p["titre"].lower()}">' \
      f'<defs><linearGradient id="j{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["c2"]}"/><stop offset=".3" stop-color="{p["jam"]}"/><stop offset=".72" stop-color="{p["jam"]}"/><stop offset="1" stop-color="{p["c2"]}"/></linearGradient><clipPath id="c{i}"><path d="{glace}"/></clipPath></defs>' \
      f'<ellipse cx="110" cy="269" rx="90" ry="8" fill="#1d0517" opacity=".28"/>' \
      f'<g clip-path="url(#c{i})"><rect width="220" height="280" fill="#fff" opacity=".6"/><path d="M0 90C40 80 70 100 110 90S180 80 220 90V280H0Z" fill="url(#j{i})"/><g class="bulles" fill="#fff" opacity=".22">{morceaux}</g></g>' \
      f'<path d="{glace}" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".75"/>' \
      f'<path d="M37 122V232" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".6"/><path d="M183 128V170" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".45"/>' \
      f'<rect x="52" y="26" width="116" height="42" rx="7" fill="#d9a441"/><rect x="52" y="26" width="116" height="9" rx="4.5" fill="#f4d58a"/><path d="M64 37V66M76 37V66M88 37V66M100 37V66M112 37V66M124 37V66M136 37V66M148 37V66" stroke="#a87721" stroke-width="2" opacity=".55"/>' \
      f'<path d="M26 134H194V232H26Z" fill="#fff8ee"/><path d="M26 140H194M26 226H194" stroke="#3a0f2e" stroke-width="1"/>' \
      f'<text x="110" y="158" text-anchor="middle" class="et-marque">La Confi<tspan class="et-suite">dence</tspan></text>' \
      f'<text x="110" y="190" text-anchor="middle" class="et-fruit" style="fill:{p["c2"]}">{p["nom"]}</text>' \
      f'<g transform="translate(34 190) scale(.3)">{dedans}</g>' \
      f'<text x="124" y="214" text-anchor="middle" class="et-petit">CONFIDENCE N°{n} · {p["poids"]} G</text></svg>'

LOGO = '<svg class="logo-mark" viewBox="0 0 48 48" aria-hidden="true"><path d="M24 4C36 4 45 12 45 23S36 42 24 42c-3 0-6-.5-8.500-1.500L5 45l3.500-9.500C5 32 3 28 3 23C3 12 12 4 24 4Z" fill="#e2305b"/><path d="M24 11c5 6.500 9 10.500 9 15.500a9 9 0 0 1-18 0C15 21.500 19 17.500 24 11Z" fill="#fff8ee"/></svg>'

LEGENDES = {"litchi": ["pot et litchis frais", "pot entouré de litchis épluchés", "gros plan sur les morceaux", "au petit-déjeuner sur une terrasse"],
            "mirabelle": ["pot et mirabelles fraîches", "au petit-déjeuner dans un verger", "pot et fruits de saison"], "groseille": ["pot et grappes de groseilles", "pot ouvert, texture de la confiture", "sur une table de jardin avec une brioche"]}
def galerie(k):
    fichiers = [f"assets/photos/{k}.webp"] + [f"assets/photos/{k}-{i}.webp" for i in range(2, 6) if (OUT / f"assets/photos/{k}-{i}.webp").exists()]
    alts = [f'{P[k]["titre"]} : {t}' for t in LEGENDES[k]]
    g = f'<figure class="grande"><img src="{fichiers[0]}" alt="{alts[0]}" width="1200" height="1200" data-grande></figure>'
    if len(fichiers) > 1:
        g += '<div class="vignettes">' + "".join(f'<button type="button" data-vue="{f}" data-alt="{a}" aria-pressed="{"true" if i == 0 else "false"}"><img src="{f}" alt="Voir : {a}" width="120" height="120"></button>' for i, (f, a) in enumerate(zip(fichiers, alts))) + "</div>"
    return g

def jauge(p):
    return f'''<div class="jauge" data-fruit="{p["fruit"]}" data-sucre="{p["sucre"]}">
<div><span>Fruits mis en œuvre</span><b>{p["fruit"]} g</b><i><em class="j-f"></em></i></div>
<div><span>Sucres totaux</span><b>{p["sucre"]} g</b><i><em class="j-s"></em></i></div><small>pour 100 g de confiture</small></div>'''


# ---------------------------------------------------------------- Images légères (voir alleger.py)
import re as _re
def alleger(html):
    """srcset 600/1200 sur les photos, vignettes en 240 px : un téléphone ne télécharge plus la photo 1200 px."""
    def un(m):
        tag, nom = m.group(0), m.group(1)
        if "srcset=" in tag or nom.endswith(("-600", "-240", "-900")): return tag
        if 'data-grande' in tag: sizes = "(max-width: 900px) 92vw, 560px"
        elif "scene-photo" in tag or "bandeau-photo" in tag: sizes = "(max-width: 1180px) 92vw, 1140px"
        elif "pot photo" in tag: sizes = "(max-width: 700px) 85vw, 340px"
        else: sizes = "(max-width: 900px) 92vw, 560px"
        return tag.replace(f'src="assets/photos/{nom}.webp"', f'src="assets/photos/{nom}.webp" srcset="assets/photos/{nom}-600.webp 600w, assets/photos/{nom}.webp 1200w" sizes="{sizes}"', 1)
    # vignettes de la galerie : image 240 px (affichée à 84 px)
    html = _re.sub(r'(<button type="button" data-vue="[^"]+"[^>]*><img src="assets/photos/)([a-z0-9-]+)(\.webp")', r'\1\2-240\3', html)
    html = _re.sub(r'<img [^>]*?src="assets/photos/([a-z0-9-]+)\.webp"[^>]*>', un, html)
    return html

# ---------------------------------------------------------------- Gabarit
def page(fichier, title, desc, h_body, cls="", jsonld=None, fil=None):
    nav = [("boutique.html", "Les confitures"), ("coffret.html", "Coffrets"), ("guide-confiture-moins-sucree.html", "Le guide"), ("mon-placard.html", "Mon placard")]
    liens = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u == fichier else ""}>{t}</a>' for u, t in nav)
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    ariane = ""
    if fil:
        ariane = '<nav class="ariane wrap" aria-label="Fil d\'Ariane"><a href="index.html">Accueil</a>' + "".join(f'<span>/</span>' + (f'<a href="{u}">{t}</a>' if u else f'<b>{t}</b>') for t, u in fil) + "</nav>"
    html = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | La Confidence</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#3a0f2e">
<link rel="icon" href="assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Fraunces:ital,opsz,wght@0,9..144,300..900;1,9..144,300..900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('js')</script>
{ld}
</head>
<body class="{cls}">
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="thermo" aria-hidden="true"><span class="thermo-val">20°</span><i><b></b></i><span class="thermo-lib">cuisson</span></div>
<p class="bandeau">Site fictif, projet étudiant : rien n'est vendu, aucun paiement n'est demandé.</p>
<header class="nav"><div class="wrap nav-row">
<a class="brand" href="index.html" aria-label="La Confidence, accueil">{LOGO}<span><b>La Confi<em>dence</em></b><small>confitures à se chuchoter</small></span></a>
<nav class="nav-links" aria-label="Sections">{liens}</nav>
<div class="panier-wrap"><button class="panier-btn" type="button" data-ouvrir-panier aria-haspopup="dialog">Panier <span data-compte>0</span></button><div class="mini" data-mini aria-hidden="true"></div></div>
</div></header>
{ariane}
<main id="contenu">{h_body}</main>
<footer class="pied"><div class="wrap">
<p class="pied-grand" aria-hidden="true">Ça reste<br><em>entre nous.</em></p>
<div class="pied-cols">
<div><h2>Les confitures</h2>{"".join(f'<a href="confiture-{k}.html">{P[k]["titre"]}</a>' for k in ORDRE)}<a href="coffret.html">Coffrets à offrir</a></div>
<div><h2>Comprendre</h2><a href="guide-confiture-moins-sucree.html">Confiture moins sucrée : le guide</a><a href="boutique.html#questions">Livraison et questions</a></div>
<div><h2>Des nouvelles, en douce</h2><form class="lettre" data-lettre><label for="mail-{fichier[:3]}">Être prévenu au retour d'un fruit</label><div><input id="mail-{fichier[:3]}" type="email" required placeholder="votre@adresse.fr" autocomplete="off"><button>Oui</button></div><p data-ok hidden>C'est noté (démonstration : rien n'est envoyé).</p></form></div>
</div>
<p class="mentions">Marque, producteurs, avis, lots, prix et dates sont inventés pour un projet de référencement (R306).</p>
</div></footer>
<aside class="tiroir" id="panier" aria-label="Votre panier" hidden><div class="tiroir-fond" data-fermer></div>
<div class="tiroir-boite" role="dialog" aria-modal="true" aria-labelledby="t-panier"><div class="tiroir-tete"><h2 id="t-panier">Votre panier</h2><button type="button" data-fermer aria-label="Fermer">×</button></div>
<div class="franco"><p data-franco-texte></p><i><b data-franco-barre></b></i></div><ul data-lignes></ul>
<div class="tiroir-bas"><p class="total"><span>Total</span><b data-total>0,00 €</b></p><p class="petit" data-livraison></p><a class="btn btn-plein" href="commande.html" data-commander>Passer commande</a></div></div></aside>
<div class="toast" role="status" aria-live="polite"></div>
<script src="assets/app.js"></script>
<script src="assets/tartine.js"></script>
</body></html>'''
    html = alleger(html)
    (OUT / fichier).write_text(html, encoding="utf-8")

# ---------------------------------------------------------------- Morceaux
def carte(k):
    p = P[k]
    return f'''<article class="carte {k} reveal" data-fruit="{p["fruit"]}" data-acide="{p["compas"][1]}" data-prix="{p["prix"]}">
<a class="carte-img" href="confiture-{k}.html">{fruit(k,"fruit f1")}{pot(k,uid="c")}{fruit(k,"fruit f2")}</a>
<div class="carte-txt"><p class="main">{p["humeur"]}</p><h3><a href="confiture-{k}.html">{p["titre"]}</a></h3><p>{p["accroche"]}</p>{jauge(p)}
<div class="achat"><p><b>{eur(p["prix"])}</b><small>{p["poids"]} g · {kilo(p)}</small></p><button class="btn btn-plein" type="button" data-ajouter="{k}">Ajouter</button></div></div></article>'''

def faq(qs):
    return "".join(f'<details class="reveal"><summary>{q}</summary><p>{r}</p></details>' for q, r in qs)
def faq_ld(qs):
    import re
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub("<[^>]+>","",r)}} for q, r in qs]}

FAQ_LIVRAISON = [
 ("Quand vais-je recevoir ma commande ?", "La date estimée s'affiche sur chaque fiche et dans le panier. Commande avant midi un jour ouvré : expédition le jour même, livraison deux jours ouvrés plus tard."),
 ("Combien coûte la livraison ?", "4,90 € en point relais, offerte dès 35 € d'achat. Retrait gratuit à l'atelier."),
 ("Et si un pot arrive cassé ?", "Chaque pot voyage calé dans du carton moulé. En cas de casse, une photo suffit pour un renvoi (service fictif)."),
]

# ---------------------------------------------------------------- Accueil
SECRETS = {"litchi":"« Je sens la rose, mais chut. »","mirabelle":"« J'ai gardé l'été pour toi. »","groseille":"« Je pique un peu. Tu vas aimer. »"}
monde = "".join(f'<a class="monde m-{k}" href="confiture-{k}.html"><span class="monde-n">Confidence n°{n}</span><span class="monde-secret">{SECRETS[k]}</span>{pot(k,uid="h")}{fruit(k,"fruit f1")}{fruit(k,"fruit f2")}<span class="monde-nom">{P[k]["nom"]}</span><span class="monde-bas">{eur(P[k]["prix"])} · {P[k]["poids"]} g <b>Découvrir</b></span></a>' for n, k in enumerate(ORDRE, 1))
ruban = "".join(f"<span>{t}</span><b>✿</b>" for t in ["« J'ai caché le dernier pot »", "« Juste une cuillère »", "« Personne ne saura »", "« C'est pour les invités »", "« Je goûte pour vérifier »", "« Il n'en reste plus, promis »"])
accueil = f'''
<section class="hero"><div class="wrap hero-in"><p class="main hero-chut">on vous dit tout…</p>
<h1><span>La confiture artisanale</span> <em>qui se confie.</em></h1>
<div class="hero-bas"><p class="chapo">Litchi, mirabelle, groseille : trois confitures cuites en petites quantités. Fruit, sucre, origine et jour de cuisson, tout est dit avant d'acheter.</p>
<div class="actions"><a class="btn btn-plein" href="boutique.html">Goûter les trois</a><a class="btn" href="coffret.html">Offrir un coffret</a><a class="btn btn-gouter" href="#tartine">Goûter du bout du doigt</a></div></div></div>
<div class="mondes">{monde}</div></section>

<div class="ruban" aria-hidden="true"><div>{ruban}{ruban}</div></div>

<section class="tartine" id="tartine" data-tartine><div class="wrap t-grille">
<div class="t-texte"><h2>Goûtez du bout <em>du doigt.</em></h2><p>Choisissez une confiture et étalez-la sur la tranche. Rien ne vous empêche d'en mélanger deux.</p>
<div class="t-pots" role="group" aria-label="Choisir la confiture à étaler">{"".join(f'<button type="button" data-fruit-t="{k}" aria-pressed="{"true" if k == "groseille" else "false"}"><img src="assets/photos/{k}.webp" alt="" width="1200" height="1200" class="ph-{k}" loading="lazy"><span>{P[k]["nom"]}</span></button>' for k in ORDRE)}</div>
<div class="t-mesure"><span>Tartine couverte</span><b class="t-taux">0 %</b><i class="t-jauge"><b></b></i></div>
<div class="t-actions"><button type="button" class="btn btn-clair" data-t-auto>Étaler pour moi</button><button type="button" class="btn btn-clair" data-t-vider>Nouvelle tranche</button></div></div>
<div class="t-scene"><canvas class="t-rendu" aria-label="Tranche de pain sur laquelle étaler la confiture"></canvas><p class="t-invite">Glissez sur le pain</p>
<div class="t-fin" aria-live="polite"><p class="t-titre"></p><div>{"".join(f'<button type="button" class="btn btn-plein" data-ajouter="{k}" hidden>+ {P[k]["nom"]} · {eur(P[k]["prix"])}</button>' for k in ORDRE)}</div></div></div></div></section>

<section class="bloc"><div class="wrap"><p class="sur">Notre promesse</p><h2 class="manifeste">Une confiture qui n'a <em>rien à cacher</em>, sauf au fond du placard.</h2>
<ol class="promesses"><li class="reveal"><h3>Tout est écrit</h3><p>Grammes de fruits et de sucres, variété, commune, numéro de lot : sur chaque fiche.</p></li><li class="reveal"><h3>Cuite en petit</h3><p>Quelques kilos par bassine et un carnet des cuissons que vous pouvez consulter.</p></li><li class="reveal"><h3>Facile à offrir</h3><p>Coffret composé en une minute, date de livraison annoncée, prix absent du colis.</p></li></ol></div></section>
'''
accueil += f'''
<section class="scene" id="carnet"><div class="scene-pin"><div class="wrap scene-grid">
<div><p class="sur">Du verger au pot</p><h2>Faites défiler, ça cuit.</h2>
<ol class="etapes">
<li><h3>On cueille mûr</h3><p>Chaque fruit n'est travaillé qu'à sa saison. Hors saison, on attend : c'est écrit sur la fiche.</p></li>
<li><h3>On cuit peu à la fois</h3><p>Une bassine en cuivre, quelques kilos, un thermomètre. La confiture prend vers 105 °C.</p></li>
<li><h3>On met en pot, à la main</h3><p>Chaque pot porte un numéro de lot, qui renvoie au fruit, à la commune et au jour de cuisson.</p></li>
</ol></div>
<div class="chaudron" aria-hidden="true"><svg viewBox="0 0 400 420">
<g class="ch-fruits">{"".join(f'<g class="chf n{n}" transform="translate({x} {y})"><g>{fruit(k,"in").replace(chr(60)+"svg class=\"in\" viewBox=\"0 0 100 100\" aria-hidden=\"true\">","").replace("</svg>","")}</g></g>' for n,(k,x,y) in enumerate([("mirabelle",70,20),("groseille",160,0),("litchi",250,30),("mirabelle",205,70),("litchi",110,80)]))}</g>
<g class="ch-vapeur" fill="none" stroke="#3a0f2e" stroke-opacity=".25" stroke-width="5" stroke-linecap="round"><path d="M140 200c-20-30 20-40 0-70"/><path d="M200 196c-20-30 20-40 0-70"/><path d="M260 200c-20-30 20-40 0-70"/></g>
<path d="M50 230H350C346 330 290 376 200 376S54 330 50 230Z" fill="#c8702f"/><path d="M76 262C90 320 130 352 180 360" fill="none" stroke="#ffd2a1" stroke-width="10" stroke-linecap="round" opacity=".7"/>
<ellipse cx="200" cy="230" rx="150" ry="30" fill="#8f4518"/><ellipse class="ch-jam" cx="200" cy="232" rx="136" ry="22" fill="#e2305b"/>
<g class="ch-bulles" fill="#ffd3dc"><circle cx="140" cy="232" r="7"/><circle cx="188" cy="240" r="5"/><circle cx="232" cy="228" r="9"/><circle cx="276" cy="236" r="5"/></g>
<circle cx="42" cy="232" r="16" fill="none" stroke="#8f4518" stroke-width="9"/><circle cx="358" cy="232" r="16" fill="none" stroke="#8f4518" stroke-width="9"/>
<g class="ch-pot">{pot("litchi","in",uid="s",dessin=True).replace('<svg class="in"','<svg x="130" y="190" width="140" height="178"')}</g></svg></div>
</div></div></section>

<section class="bloc serre"><div class="wrap"><p class="sur">La petite gamme</p><h2>Trois caractères. <em>Pas un de plus.</em></h2><div class="cartes">{"".join(carte(k) for k in ORDRE)}</div></div></section>

<section class="bloc moments"><div class="wrap reveal"><div class="moments-photos"><img class="mo-litchi" src="assets/photos/litchi-4.webp" alt="Confiture de litchi sur un croissant, en terrasse face aux vergers" width="1200" height="1200" loading="lazy"><img class="mo-mirabelle" src="assets/photos/mirabelle-2.webp" alt="Pot de confiture de mirabelle et tartine sur une table au milieu du verger" width="1200" height="1200" loading="lazy"><img class="mo-groseille" src="assets/photos/groseille-3.webp" alt="Pot de confiture de groseille et brioche sur une table de jardin" width="1200" height="1200" loading="lazy"></div><div><p class="sur">Confidences de table</p><h2>Trois moments, <em>trois pots.</em></h2><div class="moment mo-litchi"><label><input type="radio" name="moment" id="mo-litchi" checked><span class="main">Le matin</span><b>Le litchi voyage, le croissant attend.</b></label><a class="btn btn-plein" href="confiture-litchi.html">Découvrir le litchi</a></div><div class="moment mo-mirabelle"><label><input type="radio" name="moment" id="mo-mirabelle"><span class="main">Le goûter</span><b>La mirabelle au verger, la tartine à la main.</b></label><a class="btn btn-plein" href="confiture-mirabelle.html">Découvrir la mirabelle</a></div><div class="moment mo-groseille"><label><input type="radio" name="moment" id="mo-groseille"><span class="main">Le dimanche</span><b>La groseille pique, la brioche adoucit.</b></label><a class="btn btn-plein" href="confiture-groseille.html">Découvrir la groseille</a></div></div></div></section>

<section class="bloc nuit"><div class="wrap duo">
<div class="reveal"><p class="sur">Lisez le pot</p><h2>Rien n'est caché <em>(sauf le pot).</em></h2><p>Grammes de fruits, sucres, commune, variété, mois de récolte, origine du sucre : tout figure sur la fiche avant d'acheter.</p><a class="btn btn-clair" href="guide-confiture-moins-sucree.html">Apprendre à lire une étiquette</a></div>
<ul class="journal reveal"><li class="journal-t">Carnet des cuissons</li>{"".join(f'<li><time>{P[k]["cuisson"]}</time><a href="confiture-{k}.html#lot">{P[k]["nom"]}, lot {P[k]["lot"]}</a><span>{P[k]["pots"]} pots</span></li>' for k in ["mirabelle","groseille","litchi"])}</ul></div></section>

<section class="bloc"><div class="wrap offrir reveal"><div><p class="sur">À offrir</p><h2>Le coffret <em>« je t'en ai gardé »</em></h2><p>Choisissez les pots, écrivez un mot, envoyez-le directement. Le prix n'apparaît pas dans le colis.</p><a class="btn btn-plein" href="coffret.html">Composer le coffret</a></div><img class="scene-photo" src="assets/photos/trio-1.webp" alt="Les trois confitures La Confidence avec leurs fruits" width="1200" height="1200" loading="lazy"></div></section>
'''
page("index.html", "Confiture artisanale en petites cuissons", "La Confidence : trois confitures artisanales cuites en petites quantités. Fruits, sucres, origine et jour de cuisson indiqués sur chaque pot.", accueil, "accueil",
     {"@context":"https://schema.org","@type":"Organization","name":"La Confidence","slogan":"Ça reste entre nous"})

# ---------------------------------------------------------------- Catégorie
cat = f'''<section class="entete"><div class="wrap"><p class="sur">La boutique</p><h1>Confitures artisanales <em>en petites cuissons</em></h1>
<p class="chapo">Trois recettes, chacune avec son fruit, sa saison et son lot. Comparez-les d'un coup d'œil, puis choisissez.</p></div></section>
<section class="bloc serre"><div class="wrap">
<div class="filtres" role="group" aria-label="Filtrer par taux de fruit"><span>Fruits pour 100 g :</span><button aria-pressed="true" data-filtre="0">Tous</button><button aria-pressed="false" data-filtre="60">60 g et plus</button><button aria-pressed="false" data-filtre="65">65 g et plus</button><p class="petit" data-filtre-etat aria-live="polite"></p></div>
<div class="filtres" role="group" aria-label="Trier les confitures"><span>Plutôt :</span><button aria-pressed="true" data-tri="">Toutes</button><button aria-pressed="false" data-tri="fruit">Le plus de fruit</button><button aria-pressed="false" data-tri="acide">Acidulé d'abord</button><button aria-pressed="false" data-tri="prix">Petit prix d'abord</button></div>
<div class="cartes">{"".join(carte(k) for k in ORDRE)}</div>
<div class="decouverte reveal"><img class="scene-photo" src="assets/photos/trio-3.webp" alt="Trio découverte : confitures de litchi, mirabelle et groseille" width="1200" height="1200" loading="lazy"><div><p class="main">Pas encore décidé ?</p><h2>Le trio découverte</h2><p>Trois petits pots de 100 g, un de chaque, pour choisir avec la langue plutôt qu'avec les yeux.</p><div class="achat"><p><b>11,90 €</b><small>3 × 100 g · 39,67 € le kilo</small></p><button class="btn btn-plein" type="button" data-ajouter="trio">Ajouter le trio</button></div></div></div>
</div></section>
<section class="bloc"><div class="wrap"><h2>Comparer les trois</h2><div class="table-scroll"><table><thead><tr><th></th>{"".join(f'<th><a href="confiture-{k}.html">{P[k]["nom"]}</a></th>' for k in ORDRE)}</tr></thead><tbody>
{"".join(f'<tr><th>{lib}</th>' + "".join(f"<td>{f(P[k])}</td>" for k in ORDRE) + "</tr>" for lib, f in [("Fruits pour 100 g", lambda p: f'{p["fruit"]} g'), ("Sucres pour 100 g", lambda p: f'{p["sucre"]} g'), ("Origine du fruit", lambda p: p["origine"]), ("Saison", lambda p: p["saison"]), ("Prix au kilo", lambda p: eur(p["prix"]*4)), ("Coût d'une tartine (20 g)", tartine)])}</tbody></table></div></div></section>
<section class="bloc" id="questions"><div class="wrap etroit"><h2>Livraison et questions</h2>{faq(FAQ_LIVRAISON)}</div></section>'''
page("boutique.html", "Confitures artisanales : boutique en ligne", "Comparez nos confitures artisanales de litchi, mirabelle et groseille : grammes de fruits, sucres, origine, prix au kilo et date de livraison.", cat, "", faq_ld(FAQ_LIVRAISON), [("Les confitures", None)])

# ---------------------------------------------------------------- Fiches
AVIS = {
 "litchi": [("Sonia M.", 5, "On sent vraiment le fruit frais. J'en ai mis dans un yaourt, puis directement à la cuillère."),
   ("Paul R.", 4, "Très parfumée. Un peu douce pour moi, parfaite pour mes enfants."),
   ("Nadia B.", 5, "Les morceaux de litchi sont bien là. Sur une crêpe, c'est le dessert tout fait."),
   ("Thomas G.", 5, "Offerte à ma mère, qui me demande déjà où la racheter."),
   ("Claire V.", 4, "Jolie découverte avec du chèvre frais. J'aurais aimé une pointe de citron en plus."),
   ("Yanis A.", 5, "Elle me rappelle les litchis de Noël. Le pot n'a pas passé la semaine.")],
 "mirabelle": [("Hélène D.", 5, "De vrais morceaux et le goût de celle de ma grand-mère."),
   ("Karim B.", 5, "Avec du comté, je recommande sans hésiter."),
   ("Sylvie L.", 5, "Fruitée sans être écœurante. Elle part vite au petit-déjeuner."),
   ("Antoine P.", 4, "Très bonne sur du pain au levain. Les quartiers sont un peu gros pour les tartines fines."),
   ("Mélanie C.", 5, "Utilisée pour une tarte, tout le monde a cru que je l'avais faite."),
   ("Bernard F.", 4, "Bon goût de mirabelle. J'apprécie de savoir de quelle commune elle vient.")],
 "groseille": [("Julie T.", 5, "Bien acidulée, pas écœurante. Ma préférée sur la brioche."),
   ("Marc L.", 4, "Excellente. J'aurais aimé un pot plus grand."),
   ("Inès K.", 5, "La texture est lisse, sans pépins gênants. Parfaite avec du beurre salé."),
   ("Gérard M.", 5, "Elle a du caractère. Enfin une groseille qui pique un peu."),
   ("Lucie H.", 4, "Très bien en sauce avec un magret. Un peu vive pour ma fille."),
   ("Omar S.", 5, "Arrivée bien emballée, couleur superbe, goût au rendez-vous.")]}
for k in ORDRE:
    p = P[k]; c = p["compas"]
    qs = [(f"Combien de fruits contient la {p['titre'].lower()} ?", f"Elle est préparée avec {p['fruit']} g de fruits pour 100 g et contient {p['sucre']} g de sucres totaux pour 100 g."),
          (f"D'où vient le fruit ?", f"{p['variete']}, {p['commune']} ({p['origine']}), récolte de {p['recolte'].lower()}. Producteur : {p['producteur']}."),
          ("Comment la conserver après ouverture ?", "Au réfrigérateur, cuillère propre, et à consommer dans le mois.")]
    autres = "".join(f'<a class="autre {a}" href="confiture-{a}.html">{pot(a,uid="a")}<span>{P[a]["titre"]}</span></a>' for a in ORDRE if a != k)
    corps = f'''<section class="fiche {k}"><div class="wrap fiche-grid">
<div class="galerie">{galerie(k)}</div>
<div class="fiche-infos"><p class="main">{p["humeur"]}</p><h1>{p["titre"]} <em>artisanale</em></h1><a class="note" href="#avis"><span aria-hidden="true">★★★★★</span> {f"{sum(n for _,n,_ in AVIS[k])/len(AVIS[k]):.1f}".replace(".", ",")} sur 5 · {len(AVIS[k])} avis d'exemple</a><ul class="eclair"><li>{p["fruit"]} g de fruits</li><li>{p["origine"]}</li><li>Cuite le {p["cuisson"]}</li></ul><p class="chapo">{p["accroche"]} {p["texte"]}</p>
{jauge(p)}
<div class="prix"><b>{eur(p["prix"])}</b><span>pot de {p["poids"]} g<br>{kilo(p)} · environ {tartine(p)} la tartine</span></div>
<details class="pourquoi"><summary>Pourquoi ce prix ?</summary><p>Répartition indicative et fictive pour ce pot à {eur(p["prix"])} :</p><ul>{"".join(f'<li><span>{lib}</span><i style="--w:{v}%"></i><b>{v} %</b></li>' for lib, v in [("Fruits et producteur", 34), ("Cuisson et mise en pot à la main", 30), ("Pot, couvercle, étiquette, calage", 14), ("Sucre, citron, pectine", 5), ("Site, atelier et marge", 12), ("TVA", 5)])}</ul><p>Une cuisson de quelques kilos demande presque autant de temps qu'une grande : c'est ce qui sépare ce pot d'une confiture industrielle.</p></details>
<div class="ligne-achat"><div class="qte"><button type="button" data-q="-1" aria-label="Un pot de moins">−</button><output>1</output><button type="button" data-q="1" aria-label="Un pot de plus">+</button></div><button class="btn btn-plein" type="button" data-ajouter="{k}" data-avec-qte>Mettre dans mon panier</button></div>
<ul class="rassure"><li data-date></li><li>Livraison 4,90 €, offerte dès 35 €</li><li>Pot calé contre la casse, retrait gratuit à l'atelier</li></ul></div></div></section>
<div class="barre-achat {k}" data-barre><span><b>{p["titre"]}</b><small>{eur(p["prix"])} · {p["poids"]} g</small></span><button class="btn btn-plein" type="button" data-ajouter="{k}">Ajouter</button></div>

<section class="bloc"><div class="wrap duo">
<div class="compas reveal"><h2>Sa boussole du goût</h2>{"".join(f'<div class="axe"><span>{g}</span><i><b data-pos="{v}"></b></i><span>{d}</span></div>' for g,v,d in [("Discrète",c[0],"Très parfumée"),("Douce",c[1],"Acidulée"),("Lisse",c[2],"En morceaux")])}<h3>Avec quoi ?</h3><ul>{"".join(f"<li>{a}</li>" for a in p["accords"])}</ul></div>
<div class="identite reveal" id="lot"><p class="main">Carte d'identité du pot</p><h2>Lot {p["lot"]}</h2><dl>{"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a,b in [("Fruit",p["nom"]),("Variété",p["variete"]),("Producteur",p["producteur"]),("Commune",p["commune"]),("Récolte",p["recolte"]),("Cuisson",p["cuisson"]+f", {p['pots']} pots"),("Sucre","Sucre de betterave, France"),("Ingrédients",f"{p['nom'].lower()}, sucre, jus de citron, gélifiant : pectine de fruits")])}</dl></div></div></section>

<section class="bloc teinte {k}" id="avis"><div class="wrap"><h2>Ils l'ont goûtée</h2><p class="petit">{f"{sum(n for _,n,_ in AVIS[k])/len(AVIS[k]):.1f}".replace(".", ",")} sur 5, {len(AVIS[k])} avis. Avis fictifs, pour illustrer l'emplacement d'avis d'acheteurs vérifiés.</p>
<div class="avis-grille">{"".join(f'<blockquote><p>{t}</p><footer><span aria-label="{n} sur 5">{"★"*n}{"☆"*(5-n)}</span> {a}, achat vérifié (exemple)</footer></blockquote>' for a,n,t in AVIS[k])}</div>
<div class="recette reveal"><p class="main">Après l'achat</p><h2>{p["recette"][0]}</h2><p>{p["recette"][1]}</p><p class="petit">Saison : {p["saison"]}. Nous pouvons vous prévenir à la prochaine cuisson, en bas de page.</p></div></div></section>

<section class="bloc"><div class="wrap etroit"><div class="reponse reveal"><h2>En bref</h2><p>La {p["titre"].lower()} La Confidence est une confiture artisanale préparée avec {p["fruit"]} g de fruits pour 100 g ({p["variete"]}, {p["origine"]}). Le pot de {p["poids"]} g coûte {eur(p["prix"])}, avec le numéro de lot et la date de cuisson indiqués.</p><p>Pour comparer deux pots, lisez notre guide <a href="guide-confiture-moins-sucree.html">confiture moins sucrée : comment lire un pot</a>. Pour l'offrir, <a href="coffret.html">composez un coffret de confitures</a> avec cette confiture.</p></div><h2>Vos questions sur la {p["titre"].lower()}</h2>{faq(qs)}</div></section>
<section class="bloc serre"><div class="wrap"><h2>Et les deux autres ?</h2><div class="autres">{autres}</div></div></section>'''
    ld = [{"@context":"https://schema.org","@type":"Product","name":p["titre"]+" artisanale","description":p["desc"],"brand":{"@type":"Brand","name":"La Confidence"},"offers":{"@type":"Offer","price":f'{p["prix"]:.2f}',"priceCurrency":"EUR","availability":"https://schema.org/InStock"}}, faq_ld(qs)]
    page(f"confiture-{k}.html", p["title"], p["desc"], corps, f"p-{k}", ld, [("Les confitures","boutique.html"),(p["titre"],None)])

# ---------------------------------------------------------------- Coffret
choix = "".join(f'<div class="choix {k}">{pot(k,uid="k")}<b>{P[k]["nom"]}</b><small>{eur(P[k]["prix"])}</small><div class="qte"><button type="button" data-coffret="{k}" data-d="-1" aria-label="Retirer {P[k]["nom"]}">−</button><output data-n="{k}">0</output><button type="button" data-coffret="{k}" data-d="1" aria-label="Ajouter {P[k]["nom"]}">+</button></div></div>' for k in ORDRE)
coffret = f'''<section class="entete"><div class="wrap"><p class="sur">Coffret à offrir</p><h1>Un coffret de confitures <em>à composer</em></h1><p class="chapo">Deux à quatre pots, un mot de vous, envoi direct. Le prix n'est pas glissé dans le colis.</p></div></section>
<div class="wrap"><img class="bandeau-photo" src="assets/photos/trio-2.webp" alt="Coffret de trois confitures vu du dessus, avec fruits et cuillères" width="1200" height="1200"></div>
<section class="bloc serre"><div class="wrap coffret-grid"><div>
<h2 class="pas">1. Pour qui ?</h2><div class="filtres" data-idees><button aria-pressed="false" data-idee="1,1,0">Un merci</button><button aria-pressed="false" data-idee="1,1,1">Des gourmands</button><button aria-pressed="false" data-idee="0,2,2">Des grands-parents</button></div>
<label class="budget">Ou partez de votre budget <select data-budget><option value="">Choisir</option><option value="20">jusqu\'à 20 €</option><option value="26">jusqu\'à 26 €</option><option value="35">jusqu\'à 35 €</option></select></label><h2 class="pas">2. Quels pots ?</h2><div class="choix-grid">{choix}</div>
<h2 class="pas">3. Votre mot</h2><label class="sr" for="mot">Message dans le coffret</label><textarea id="mot" maxlength="120" rows="2" placeholder="Je t'en ai gardé un, ne le dis à personne."></textarea>
<h2 class="pas">4. Envoi</h2><label class="case"><input type="checkbox" data-direct> Envoyer directement à la personne, sans prix dans le colis</label><fieldset class="dest" data-dest hidden><legend class="sr">Adresse du destinataire</legend><label>Prénom et nom<input name="nom" autocomplete="off"></label><label>Adresse<input name="rue" autocomplete="off"></label><label>Code postal<input name="cp" inputmode="numeric" maxlength="5" autocomplete="off"></label><label>Ville<input name="ville" autocomplete="off"></label><p class="petit">Démonstration : l\'adresse n\'est ni enregistrée ni envoyée.</p></fieldset></div>
<div class="apercu"><div class="boite"><div class="boite-pots" data-apercu></div><p class="boite-mot main" data-mot>Votre mot apparaîtra ici.</p></div>
<div class="achat"><p><b data-prix-coffret>0,00 €</b><small>pots + écrin 3,50 €</small></p><button class="btn btn-plein" type="button" data-ajouter-coffret disabled>Choisissez 2 à 4 pots</button></div><p class="petit" data-date></p></div></div></section>
<section class="bloc"><div class="wrap etroit"><div class="reponse"><h2>Quel coffret de confitures offrir ?</h2><p>Pour un merci, deux pots (litchi et mirabelle). Pour des gourmands, les trois parfums. Pour des amateurs de tradition, deux mirabelles et deux groseilles. Comptez de 18,30 € à 30,30 €, écrin compris, livraison en sus sous 35 €.</p></div></div></section>'''
cof_q = [("Quel coffret de confitures offrir ?", "Pour un merci, deux pots (litchi et mirabelle). Pour des gourmands, les trois parfums. Pour des amateurs de tradition, deux mirabelles et deux groseilles. Comptez de 18,30 € à 30,30 €, écrin compris, livraison en sus sous 35 €.")]
cof_ld = [{"@context":"https://schema.org","@type":"Product","name":"Coffret de confitures artisanales à composer","description":"Coffret cadeau de 2 à 4 pots de confiture La Confidence (litchi, mirabelle, groseille), avec écrin et message personnalisé.","brand":{"@type":"Brand","name":"La Confidence"},"offers":{"@type":"AggregateOffer","priceCurrency":"EUR","lowPrice":"16.50","highPrice":"35.10","offerCount":"15","availability":"https://schema.org/InStock"}}, faq_ld(cof_q)]
page("coffret.html", "Coffret de confitures artisanales à offrir", "Composez un coffret cadeau de confitures artisanales : 2 à 4 pots, message personnalisé, envoi direct et date de livraison annoncée.", coffret, "", cof_ld, [("Coffret à offrir", None)])

# ---------------------------------------------------------------- Guide
qs = [("Une confiture peut-elle être vraiment peu sucrée ?", "Sous le nom de « confiture », la loi impose un minimum de sucres (55 % de matière sèche soluble en France) et, depuis le 14 juin 2026, au moins 450 g de fruits par kg. Une préparation nettement moins sucrée porte un autre nom."),
      ("Comment comparer deux pots ?", "Regardez, pour 100 g, les fruits mis en œuvre et les sucres totaux. À sucres proches, celui qui annonce plus de fruit a plus de goût à la cuillère."),
      ("Quelle quantité de confiture met-on sur une tartine ?", "Nous comptons 20 g, soit une bonne cuillère à soupe rase. Avec 57 g de sucres pour 100 g, cela fait environ 11 g de sucres par tartine."),
      ("Existe-t-il des confitures sans sucre ajouté ?", "Les produits sans sucre ajouté ne portent en général pas la dénomination « confiture », qui impose une quantité minimale de sucres. Nous ne proposons que des confitures, avec les chiffres précis sur chaque pot."),
      ("Quelle confiture choisir pour un goût moins sucré ?", "L'acidité réduit la sensation de sucre : la <a href=\"confiture-groseille.html\">confiture de groseille</a> paraît la moins douce, même si elle n'est pas la moins sucrée.")]
guide = f'''<article class="guide"><header class="entete"><div class="wrap etroit"><p class="sur">Le guide</p><h1>Confiture moins sucrée : <em>comment lire un pot</em></h1><p class="chapo"><b>La réponse courte :</b> comparez les fruits et les sucres pour 100 g. Une « confiture » contient forcément beaucoup de sucre ; ce qui change d'un pot à l'autre, c'est la place laissée au fruit et l'acidité.</p></div></header>
<div class="wrap etroit">
<h2>Deux chiffres à chercher</h2><p>« Préparée avec X g de fruits pour 100 g » dit combien de fruit est entré dans la bassine. « Teneur en sucres » additionne le sucre du fruit et le sucre ajouté. Les deux totaux peuvent dépasser 100 parce que l'eau du fruit s'évapore à la cuisson.</p>
<h2>Pourquoi une confiture reste forcément sucrée</h2><p>Le sucre ne sert pas qu'à sucrer. Il conserve le pot fermé comme ouvert, il aide la pectine du fruit à faire prendre la confiture, et il donne cette texture qui nappe la tartine au lieu de couler. C'est pour cela que la loi fixe un minimum de sucres pour avoir le droit d'écrire « confiture » sur l'étiquette. Enlever beaucoup de sucre sans rien changer d'autre donne une préparation qui se garde mal et qui n'est plus une confiture.</p>
<h2>Exemple : comparer deux étiquettes pas à pas</h2><p>Prenons un pot d'exemple (fictif) et notre <a href="confiture-litchi.html">confiture de litchi</a>. On lit les deux chiffres pour 100 g, puis on calcule ce qui arrive vraiment sur une tartine de 20 g.</p>
<div class="table-scroll"><table><thead><tr><th>Pour une tartine de 20 g</th><th>Pot d'exemple</th><th>Litchi La Confidence</th></tr></thead><tbody><tr><th>Fruits pour 100 g</th><td>45 g</td><td>62 g</td></tr><tr><th>Sucres pour 100 g</th><td>63 g</td><td>57 g</td></tr><tr><th>Fruits sur la tartine</th><td>9,0 g</td><td>12,4 g</td></tr><tr><th>Sucres sur la tartine</th><td>12,6 g</td><td>11,4 g</td></tr></tbody></table></div>
<p>Le calcul est simple : on multiplie le chiffre pour 100 g par 0,2 (20 g, c'est un cinquième de 100 g). Le deuxième pot apporte 1,2 g de sucres de moins par tartine, soit environ 10 % de moins, et 3,4 g de fruits de plus. L'écart paraît petit sur une tartine, mais sur quatre tartines par semaine il représente près de 5 g de sucres, et surtout on goûte davantage le fruit. Le but n'est donc pas de promettre une confiture « légère », mais de savoir lire ce qu'on achète.</p>
<h2>Testez : combien de sucre sur vos tartines ?</h2>
<div class="simu"><label for="nb">Tartines par semaine : <output data-nb>4</output></label><input id="nb" type="range" min="1" max="21" value="4"><p data-simu></p></div>
<h2>Nos trois pots, sans maquillage</h2><div class="table-scroll"><table><thead><tr><th>Confiture</th><th>Fruits</th><th>Sucres</th></tr></thead><tbody>{"".join(f'<tr><th><a href="confiture-{k}.html">{P[k]["titre"]}</a></th><td>{P[k]["fruit"]} g</td><td>{P[k]["sucre"]} g</td></tr>' for k in ORDRE)}</tbody></table></div>
<h2>Trois réflexes pour choisir une confiture moins sucrée</h2><ul class="liste"><li><b>Cherchez les grammes de fruits.</b> À sucres proches, le pot qui annonce le plus de fruits a le plus de goût.</li><li><b>Pensez à l'acidité.</b> Un fruit acide, comme la <a href="confiture-groseille.html">groseille</a>, rend la tartine moins douce sans changer le chiffre de sucres.</li><li><b>Ajustez la portion.</b> Une couche plus fine sur du pain beurré ou du fromage frais donne la même impression de douceur avec moins de confiture.</li></ul>
<p>Pour aller plus loin, la <a href="confiture-mirabelle.html">confiture de mirabelle</a> est celle qui contient le plus de fruits de notre gamme (65 g pour 100 g), et la <a href="coffret.html">page coffret</a> permet de goûter les trois sans choisir.</p>
<h2>Questions fréquentes</h2>{faq(qs)}
<p class="petit">Repères réglementaires : fiche DGCCRF « Confitures, gelées, marmelades ». Valeurs des recettes fictives.</p>
<p><a class="btn btn-plein" href="boutique.html">Voir les trois confitures</a></p></div></article>'''
page("guide-confiture-moins-sucree.html", "Confiture moins sucrée : comment bien choisir", "Confiture moins sucrée : peut-on en acheter ? Lisez les grammes de fruits et de sucres pour comparer deux pots et choisir la moins douce.", guide, "", faq_ld(qs), [("Guide : confiture moins sucrée", None)])

# ---------------------------------------------------------------- Commande et suivi
cmd = '''<section class="entete"><div class="wrap etroit"><p class="sur">Commande</p><h1>Presque <em>dans le placard</em></h1></div></section>
<section class="bloc serre"><div class="wrap etroit">
<div data-etape="recap"><ul class="recap" data-recap></ul><p class="total"><span>Total, livraison comprise</span><b data-total-cmd></b></p>
<fieldset class="modes"><legend>Comment la recevoir ?</legend><label><input type="radio" name="mode" value="relais" checked> Point relais</label><label><input type="radio" name="mode" value="atelier"> Retrait à l'atelier (gratuit)</label></fieldset>
<p data-date></p><button class="btn btn-plein" type="button" data-valider>Simuler la commande</button><p class="petit">Démonstration : aucune coordonnée ni carte bancaire n'est demandée.</p></div>
<div data-etape="merci" hidden><p class="main gros">Merci, c'est entre nous.</p><h2>Et maintenant ?</h2>
<ol class="suivi"><li class="fait">Commande reçue (simulation)</li><li>Préparation à l'atelier</li><li>En route</li><li>Dans votre placard</li></ol>
<div class="apres"><div><h3>Conserver</h3><p>Fermé, à l'abri de la lumière. Ouvert, au frais et dans le mois.</p></div><div><h3>Cuisiner</h3><p><a href="confiture-mirabelle.html">La tarte express mirabelle-amande</a></p></div><div><h3>Rendre le pot</h3><p>Rapportez 6 pots vides à l'atelier, le 7e est offert (fictif).</p></div><div><h3>Donner votre avis</h3><p><a href="mon-placard.html#avis">Laisser un avis</a> (un e-mail partirait dix jours après la livraison).</p></div></div>
<p class="actions"><a class="btn btn-plein" href="mon-placard.html">Ouvrir mon placard</a><button class="btn" type="button" data-recommander>Reprendre la même commande</button></p></div></div></section>'''
page("commande.html", "Votre commande", "Récapitulatif et suivi de commande (démonstration).", cmd, "")

# ---------------------------------------------------------------- Mon placard (fidélisation)
saisons = "".join(f'<li class="{k}">{fruit(k)}<div><b>{P[k]["nom"]}</b><span>Cuisson : {P[k]["saison"].lower()}</span></div><button class="btn" type="button" data-alerte="{k}" aria-pressed="false">Me prévenir</button></li>' for k in ORDRE)
placard = f'''<section class="entete"><div class="wrap"><p class="sur">Après l'achat</p><h1>Mon placard <em>à confidences</em></h1><p class="chapo">Vos commandes, vos tampons, votre avis et le retour des fruits. Tout reste dans ce navigateur (démonstration).</p></div></section>
<section class="bloc serre"><div class="wrap duo">
<div class="tampons-bloc"><h2>La carte des confidents</h2><p>Un tampon par pot acheté. Au sixième, le septième est offert.</p><ol class="tampons" data-tampons></ol><p class="petit" data-tampons-texte></p></div>
<div><h2>Mes commandes</h2><div data-historique></div></div></div></section>
<section class="bloc teinte" id="avis"><div class="wrap etroit"><h2>Votre avis, <em>à voix haute</em></h2>
<form class="avis-form" data-avis><label>Quelle confiture ?<select name="pot">{"".join(f'<option value="{P[k]["nom"]}">{P[k]["titre"]}</option>' for k in ORDRE)}</select></label>
<fieldset class="etoiles"><legend>Votre note</legend>{"".join(f'<input type="radio" name="note" id="n{i}" value="{i}" required><label for="n{i}" aria-label="{i} sur 5">★</label>' for i in (5,4,3,2,1))}</fieldset>
<label>Ce que vous en diriez à un ami<textarea name="texte" rows="3" required maxlength="300"></textarea></label><button class="btn btn-plein">Envoyer mon avis</button></form><ul data-mes-avis></ul></div></section>
<section class="bloc"><div class="wrap etroit"><h2>Le retour des fruits</h2><ul class="saisons">{saisons}</ul>
<h2 class="suite">Que faire du pot entamé ?</h2><div class="apres">{"".join(f'<div><h3>{P[k]["recette"][0]}</h3><p>{P[k]["recette"][1]}</p><a href="confiture-{k}.html">{P[k]["titre"]}</a></div>' for k in ORDRE)}<div><h3>Rendre le pot</h3><p>Rapportez vos pots vides à l'atelier : un tampon de plus tous les deux pots (fictif).</p></div></div></div></section>'''
page("mon-placard.html", "Mon placard : fidélité et suivi", "Retrouvez vos commandes, vos tampons de fidélité, donnez votre avis et soyez prévenu au retour de chaque fruit.", placard, "", None, [("Mon placard", None)])

(OUT / "assets" / "photos").mkdir(parents=True, exist_ok=True)
(OUT / "assets" / "favicon.svg").write_text(LOGO.replace('<svg class="logo-mark"', '<svg xmlns="http://www.w3.org/2000/svg"'), encoding="utf-8")
print("Pages générées dans", OUT)
