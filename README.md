# La Confidence — site de démonstration (V4)

Site e-commerce fictif d'une confiturerie artisanale (litchi, mirabelle, groseille), réalisé en MMI (R306 Référencement).
HTML / CSS / JavaScript purs, sans framework ni dépendance : on ouvre `index.html` et ça marche.

## Récupérer le site

```
git clone https://github.com/Pil-bytes/la-confidence-site.git
```

ou bouton **Code → Download ZIP**. Pour tester en local : `python -m http.server 8000` puis http://localhost:8000.

## Ce que contient la V4

- Pages : accueil, boutique, 3 fiches produit, coffret, guide « confiture moins sucrée », commande, mon placard.
- Panier (localStorage) avec animation de vol du pot, aperçu au survol, pot qui s'ouvre au survol.
- Effet « tartine » en WebGL (`assets/tartine.js`).
- SEO / GEO : title, méta, JSON-LD, maillage interne, `llms.txt`.
- `_source/build.py` : le script qui génère les pages HTML.

## Utilisation

Dépôt en lecture seule, à réutiliser dans vos portfolios. Merci de mentionner la source.
Les photos ont été retouchées avec une IA ; le site, la marque et les prix sont fictifs.
