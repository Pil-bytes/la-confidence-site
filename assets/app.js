// La Confidence : panier, coffret, animations. Tout reste dans le navigateur.
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const PRIX = { litchi: 7.9, mirabelle: 6.9, groseille: 6.5, trio: 11.9 };
  const NOM = { litchi: 'Confiture de litchi', mirabelle: 'Confiture de mirabelle', groseille: 'Confiture de groseille', trio: 'Trio découverte' };
  const FRANCO = 35, PORT = 4.9, ECRIN = 3.5;
  const eur = (v) => v.toFixed(2).replace('.', ',') + ' €';

  // ---------- Panier (localStorage, avec repli en mémoire) ----------
  let panier = [];
  const lire = () => { try { panier = JSON.parse(localStorage.getItem('confidence-panier')) || []; } catch { /* stockage indisponible */ } };
  const garder = () => { try { localStorage.setItem('confidence-panier', JSON.stringify(panier)); } catch { /* idem */ } };
  const total = () => panier.reduce((s, l) => s + l.prix * l.q, 0);

  // Recadrage du pot dans chaque photo : centre (cx, cy) et côté s, en fraction de l'image
  const CADRE = { litchi: [.5, .5, .62], mirabelle: [.33, .47, .74], groseille: [.34, .48, .62], trio: [.5, .5, .8] };
  const PHOTO = (k) => (k === 'trio' || String(k).startsWith('coffret') ? 'trio-1' : k);
  function vignette(k, taille) {
    const [cx, cy, s] = CADRE[PHOTO(k)] || CADRE.trio, n = document.createElement('i');
    n.className = 'vignette';
    n.style.cssText = `width:${taille}px;height:${taille}px;background-image:url(assets/photos/${PHOTO(k)}-600.webp);background-size:${100 / s}%;background-position:${((cx - s / 2) / (1 - s)) * 100}% ${((cy - s / 2) / (1 - s)) * 100}%`;
    return n;
  }
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Le pot sort de sa photo et file dans le panier
  function voler(depart, k) {
    return new Promise((fini) => {
      const cible = $('.panier-btn').getBoundingClientRect();
      const carte = depart.closest('.carte'), src = carte ? $('img', carte) : $('[data-grande]');
      const r = (src || depart).getBoundingClientRect();
      const taille = Math.max(70, Math.min(150, (src ? r.width : 140) * .42));
      const x0 = r.left + r.width / 2 - taille / 2, y0 = r.top + r.height / 2 - taille / 2;
      const x1 = cible.left + cible.width / 2 - taille / 2, y1 = cible.top + cible.height / 2 - taille / 2;
      const v = vignette(k, taille);
      v.classList.add('envol');
      v.style.left = x0 + 'px'; v.style.top = y0 + 'px';
      document.body.append(v);
      const dx = x1 - x0, dy = y1 - y0, fin = 38 / taille;
      const a = v.animate([
        { transform: 'translate(0,0) scale(.85) rotate(0)', borderRadius: '20%', offset: 0 },
        { transform: `translate(${dx * .08}px,${dy * .08 - 34}px) scale(1.12) rotate(-6deg)`, borderRadius: '24%', offset: .22, easing: 'cubic-bezier(.5,0,.8,.5)' },
        { transform: `translate(${dx}px,${dy}px) scale(${fin}) rotate(14deg)`, borderRadius: '50%', offset: 1 },
      ], { duration: 850, easing: 'cubic-bezier(.35,0,.25,1)', fill: 'forwards' });
      a.onfinish = () => { v.remove(); fini(); };
      a.oncancel = () => { v.remove(); fini(); };
    });
  }

  function ajouter(ligne, depart) {
    const deja = panier.find((l) => l.id === ligne.id);
    if (deja) deja.q += ligne.q; else panier.push(ligne);
    garder(); peindre();
    const arrivee = () => {
      const b = $('.panier-btn'); b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop');
      dire('Dans le panier. Ça reste entre nous.');
      montrerMini();
    };
    if (depart && !calme) voler(depart, ligne.id.split(':')[0]).then(arrivee); else arrivee();
  }

  // Le pot s'ouvre au survol : photo ouverte par-dessous, couvercle (calque détouré) qui se soulève
  const PIVOT = { litchi: '50% 36%', mirabelle: '35% 25%', groseille: '38% 30%' };
  const SOULEVE = { litchi: '-2% -9% -11deg', mirabelle: '-1% -3.5% -7deg', groseille: '-2% -8% -10deg' };
  $$('.carte-img img.photo').forEach((img) => {
    const k = Object.keys(PIVOT).find((n) => img.classList.contains('ph-' + n));
    if (!k) return;
    const w = el('span'); w.className = 'ouvrable'; w.style.setProperty('--pivot', PIVOT[k]); const [lx, ly, lr] = SOULEVE[k].split(' '); w.style.setProperty('--lx', lx); w.style.setProperty('--ly', ly); w.style.setProperty('--lr', lr);
    const calque = (nom) => { const i = new Image(); i.className = `pot photo ph-${k} ov ov-${nom}`; i.alt = ''; i.decoding = 'async'; i.dataset.src = `assets/photos/${k}-${nom === 'couv' ? 'couvercle' : 'ouvert'}-900.webp`; i.setAttribute('aria-hidden', 'true'); return i; };
    img.replaceWith(w); w.append(img, calque('ouvert'), calque('couv'));
    // les deux calques ne se chargent qu'au premier survol (ou focus) : rien de plus à télécharger tant qu'on n'y touche pas
    const charger = () => $$('img.ov', w).forEach((i) => { if (i.dataset.src) { i.src = i.dataset.src; delete i.dataset.src; } });
    ['pointerenter', 'focusin', 'touchstart'].forEach((e) => w.closest('.carte-img').addEventListener(e, charger, { once: true, passive: true }));
  });

  // Aperçu du panier au survol (ou au focus) du bouton
  let minuteMini;
  function montrerMini() {
    if (!matchMedia('(hover: hover)').matches) return;
    const w = $('.panier-wrap'); w.classList.add('ouvert');
    clearTimeout(minuteMini); minuteMini = setTimeout(() => w.classList.remove('ouvert'), 2600);
  }
  function peindreMini() {
    const m = $('[data-mini]');
    if (!panier.length) { m.replaceChildren(el('p', 'Votre panier attend son premier pot.')); return; }
    const ul = el('ul');
    panier.slice(-4).reverse().forEach((l) => {
      const li = el('li'), g = el('span');
      g.append(el('b', l.nom), el('small', `${l.q} × ${eur(l.prix)}`));
      li.append(vignette(l.id.split(':')[0], 46), g, el('em', eur(l.prix * l.q)));
      ul.append(li);
    });
    const plus = panier.length > 4 ? el('p', `+ ${panier.length - 4} autre${panier.length > 5 ? 's' : ''} article${panier.length > 5 ? 's' : ''}`) : null;
    const bas = el('div'); bas.className = 'mini-bas';
    const t = el('p'); t.append(el('span', 'Total'), el('b', eur(total())));
    const voir = el('button', 'Voir le panier'); voir.type = 'button'; voir.onclick = () => { $('.panier-wrap').classList.remove('ouvert'); ouvrir(); };
    voir.className = 'btn btn-plein';
    bas.append(t, voir);
    m.replaceChildren(...[ul, plus, bas].filter(Boolean));
  }
  let minuteur;
  function dire(t) { const n = $('.toast'); n.textContent = t; n.classList.add('on'); clearTimeout(minuteur); minuteur = setTimeout(() => n.classList.remove('on'), 2200); }

  // ---------- Date de livraison estimée : avant midi, puis 2 jours ouvrés ----------
  function dateLivraison() {
    const d = new Date();
    const ouvre = (x) => x.getDay() % 6 !== 0;
    const suivant = () => { do d.setDate(d.getDate() + 1); while (!ouvre(d)); };
    if (!ouvre(d) || d.getHours() >= 12) suivant();
    suivant(); suivant();
    return d.toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' });
  }

  function el(tag, texte) { const n = document.createElement(tag); if (texte != null) n.textContent = texte; return n; }

  function peindre() {
    $$('[data-compte]').forEach((n) => { n.textContent = panier.reduce((s, l) => s + l.q, 0); });
    const t = total(), reste = FRANCO - t;
    $('[data-franco-texte]').textContent = !panier.length ? 'Votre panier attend son premier pot.' : reste > 0 ? `Plus que ${eur(reste)} pour la livraison offerte.` : 'Livraison offerte !';
    $('[data-franco-barre]').style.width = Math.min(100, (t / FRANCO) * 100) + '%';
    $('[data-total]').textContent = eur(t);
    $('[data-livraison]').textContent = `Livraison estimée : ${dateLivraison()}.`;
    $('[data-commander]').hidden = !panier.length;
    $('[data-lignes]').replaceChildren(...panier.map((l, i) => {
      const li = el('li'), g = el('div'), q = el('div');
      g.append(el('b', l.nom), el('small', `${eur(l.prix)}${l.detail ? ' · ' + l.detail : ''}`));
      q.className = 'qte';
      [['−', -1, 'Retirer un'], [null], ['+', 1, 'Ajouter un']].forEach(([s, d, lib]) => {
        if (s === null) return q.append(el('output', l.q));
        const b = el('button', s); b.type = 'button'; b.setAttribute('aria-label', lib);
        b.onclick = () => { l.q += d; if (l.q < 1) panier.splice(i, 1); garder(); peindre(); };
        q.append(b);
      });
      li.append(g, q); return li;
    }));
    peindreMini();
    peindreCommande();
  }

  const tiroir = $('#panier');
  let retour;
  const ouvrir = () => { retour = document.activeElement; tiroir.hidden = false; document.body.style.overflow = 'hidden'; $('.tiroir-tete button').focus(); };
  const fermer = () => { tiroir.hidden = true; document.body.style.overflow = ''; retour?.focus(); };
  $('[data-ouvrir-panier]').onclick = ouvrir;
  $$('[data-fermer]').forEach((n) => { n.onclick = fermer; });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && !tiroir.hidden) fermer(); });

  // ---------- Quantité sur la fiche, boutons « Ajouter » ----------
  let qte = 1;
  $$('[data-q]').forEach((b) => { b.onclick = () => { qte = Math.max(1, Math.min(12, qte + Number(b.dataset.q))); $('output', b.parentElement).textContent = qte; }; });
  $$('[data-ajouter]').forEach((b) => { b.onclick = () => { const k = b.dataset.ajouter; ajouter({ id: k, nom: NOM[k], prix: PRIX[k], q: b.hasAttribute('data-avec-qte') ? qte : 1 }, b); }; });
  $$('[data-date]').forEach((n) => { n.textContent = `Commandé maintenant, chez vous ${dateLivraison()} (estimation).`; });

  // ---------- Galerie de la fiche ----------
  $$('[data-vue]').forEach((b) => { b.onclick = () => {
    const g = $('[data-grande]');
    g.src = b.dataset.vue; g.srcset = `${b.dataset.vue.replace('.webp', '-600.webp')} 600w, ${b.dataset.vue} 1200w`; g.alt = b.dataset.alt;
    $$('[data-vue]').forEach((x) => x.setAttribute('aria-pressed', x === b));
  }; });

  // ---------- Tri de la boutique ----------
  $$('[data-tri]').forEach((b) => { b.onclick = () => {
    $$('[data-tri]').forEach((x) => x.setAttribute('aria-pressed', x === b));
    const c = b.dataset.tri, grille = $('.cartes');
    const rang = (n) => c === 'prix' ? Number(n.dataset.prix) : c ? -Number(n.dataset[c]) : ['litchi', 'mirabelle', 'groseille'].findIndex((k) => n.classList.contains(k));
    $$('.carte', grille).sort((a, z) => rang(a) - rang(z)).forEach((n) => grille.append(n));
  }; });

  // ---------- Filtre par taux de fruit ----------
  $$('[data-filtre]').forEach((b) => { b.onclick = () => {
    $$('[data-filtre]').forEach((x) => x.setAttribute('aria-pressed', x === b));
    let vus = 0;
    $$('.cartes .carte').forEach((c) => { c.hidden = Number(c.dataset.fruit) < Number(b.dataset.filtre); if (!c.hidden) vus++; });
    $('[data-filtre-etat]').textContent = `${vus} confiture${vus > 1 ? 's' : ''} affichée${vus > 1 ? 's' : ''}.`;
  }; });

  // ---------- Coffret ----------
  const apercu = $('[data-apercu]');
  if (apercu) {
    const n = { litchi: 0, mirabelle: 0, groseille: 0 };
    const compte = () => n.litchi + n.mirabelle + n.groseille;
    const prix = () => Object.keys(n).reduce((s, k) => s + n[k] * PRIX[k], 0) + (compte() ? ECRIN : 0);
    const maj = () => {
      Object.keys(n).forEach((k) => { $(`[data-n="${k}"]`).textContent = n[k]; });
      // On ne redessine que la différence pour n'animer que le nouveau pot.
      Object.keys(n).forEach((k) => {
        const la = $$(`.pot[data-k="${k}"]`, apercu);
        for (let i = la.length; i < n[k]; i++) { const c = $(`.choix.${k} .pot`).cloneNode(true); c.dataset.k = k; apercu.append(c); }
        la.slice(n[k]).forEach((x) => x.remove());
      });
      $('[data-prix-coffret]').textContent = eur(prix());
      const b = $('[data-ajouter-coffret]'), ok = compte() >= 2;
      b.disabled = !ok; b.textContent = ok ? 'Ajouter le coffret' : 'Choisissez 2 à 4 pots';
    };
    $$('[data-coffret]').forEach((b) => { b.onclick = () => {
      const k = b.dataset.coffret, d = Number(b.dataset.d);
      if (d > 0 && compte() >= 4) return dire('Le coffret est plein : 4 pots.');
      n[k] = Math.max(0, n[k] + d); maj();
    }; });
    $$('[data-idee]').forEach((b) => { b.onclick = () => {
      $$('[data-idee]').forEach((x) => x.setAttribute('aria-pressed', x === b));
      [n.litchi, n.mirabelle, n.groseille] = b.dataset.idee.split(',').map(Number); maj();
    }; });
    // Budget : le plus de pots possible, puis le plus de parfums, puis le plus proche du budget
    $('[data-budget]').onchange = (e) => {
      const max = Number(e.target.value);
      if (!max) return;
      let mieux = null;
      for (let a = 0; a <= 4; a++) for (let m = 0; a + m <= 4; m++) for (let g = 0; a + m + g <= 4; g++) {
        const c = a + m + g, p = a * PRIX.litchi + m * PRIX.mirabelle + g * PRIX.groseille + ECRIN;
        if (c < 2 || p > max) continue;
        const note = [c, [a, m, g].filter(Boolean).length, p];
        const i = mieux ? note.findIndex((v, k) => v !== mieux.note[k]) : 0;
        if (!mieux || (i >= 0 && note[i] > mieux.note[i])) mieux = { note, q: [a, m, g] };
      }
      if (mieux) { [n.litchi, n.mirabelle, n.groseille] = mieux.q; $$('[data-idee]').forEach((x) => x.setAttribute('aria-pressed', false)); maj(); }
    };
    $('[data-direct]').onchange = (e) => {
      const d = $('[data-dest]'); d.hidden = !e.target.checked;
      $$('input', d).forEach((i) => { i.required = e.target.checked; });
    };
    $('#mot').oninput = (e) => { $('[data-mot]').textContent = e.target.value || 'Votre mot apparaîtra ici.'; };
    $('[data-ajouter-coffret]').onclick = () => {
      const vide = $$('[data-dest] input').find((i) => i.required && !i.value.trim());
      if (vide) { vide.focus(); return dire('Complétez l’adresse du destinataire.'); }
      const envoi = $('[data-direct]').checked ? ', envoi direct' : '';
      const detail = Object.keys(n).filter((k) => n[k]).map((k) => `${n[k]} ${k}`).join(', ') + envoi;
      ajouter({ id: `coffret:${detail}:${$('#mot').value}`, nom: 'Coffret à offrir', detail, prix: prix(), q: 1 }, $('[data-ajouter-coffret]'));
    };
  }

  // ---------- Commande simulée ----------
  function peindreCommande() {
    const recap = $('[data-recap]');
    if (!recap) return;
    const relais = $('input[name="mode"]:checked').value === 'relais';
    recap.replaceChildren(...(panier.length ? panier.map((l) => { const li = el('li'); li.append(el('span', `${l.q} × ${l.nom}`), el('b', eur(l.prix * l.q))); return li; }) : [el('li', 'Votre panier est vide.')]));
    const port = relais && panier.length && total() < FRANCO ? PORT : 0;
    $('[data-total-cmd]').textContent = eur(total() + port);
    $('[data-valider]').disabled = !panier.length;
  }
  $$('input[name="mode"]').forEach((r) => { r.onchange = peindreCommande; });
  const valider = $('[data-valider]');
  if (valider) {
    let derniere = [];
    valider.onclick = () => { derniere = panier; noterCommande(panier); panier = []; garder(); peindre(); $('[data-etape="recap"]').hidden = true; $('[data-etape="merci"]').hidden = false; scrollTo(0, 0); };
    $('[data-recommander]').onclick = () => { derniere.forEach((l) => ajouter({ ...l })); ouvrir(); };
  }

  // ---------- Barre d'achat de la fiche (quand le bouton principal est sorti de l'écran) ----------
  const barre = $('[data-barre]'), principal = $('[data-avec-qte]');
  if (barre && principal && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => { barre.classList.toggle('on', !e.isIntersecting && e.boundingClientRect.top < 0); }).observe(principal);
  }

  // ---------- Mon placard ----------
  function stock(cle, defaut) { try { return JSON.parse(localStorage.getItem('confidence-' + cle)) ?? defaut; } catch { return defaut; } }
  function ecrire(cle, v) { try { localStorage.setItem('confidence-' + cle, JSON.stringify(v)); } catch { /* stockage indisponible */ } }
  function noterCommande(lignes) {
    const pots = lignes.reduce((s, l) => s + l.q * (l.id === 'trio' ? 3 : l.id.startsWith('coffret') ? (l.detail.match(/\d+/g) || []).reduce((a, n) => a + Number(n), 0) : 1), 0);
    ecrire('commandes', [{ date: new Date().toLocaleDateString('fr-FR'), lignes, pots }, ...stock('commandes', [])]);
  }
  const histo = $('[data-historique]');
  if (histo) {
    const cmds = stock('commandes', []);
    const pots = cmds.reduce((s, c) => s + c.pots, 0), pleins = pots && (pots % 6 || 6);
    $('[data-tampons]').replaceChildren(...Array.from({ length: 6 }, (_, i) => { const li = el('li', i < pleins ? '✿' : i + 1); li.className = i < pleins ? 'plein' : ''; return li; }));
    $('[data-tampons-texte]').textContent = pleins === 6 ? 'Carte complète : le prochain pot est offert.' : `Encore ${6 - pleins} pot(s) avant le pot offert.`;
    histo.replaceChildren(...(cmds.length ? cmds.map((c) => {
      const d = el('div'); d.className = 'commande';
      const b = el('button', 'Recommander'); b.type = 'button'; b.className = 'btn';
      b.onclick = () => { c.lignes.forEach((l) => ajouter({ ...l })); ouvrir(); };
      d.append(el('b', `Commande du ${c.date}`), el('p', c.lignes.map((l) => `${l.q} × ${l.nom}`).join(', ')), b);
      return d;
    }) : [el('p', 'Aucune commande pour l’instant. Simulez-en une depuis le panier.')]));

    const liste = $('[data-mes-avis]');
    const montrer = () => liste.replaceChildren(...stock('avis', []).map((a) => { const li = el('li'), q = el('blockquote'); q.append(el('p', a.texte), el('footer', `${'★'.repeat(a.note)} ${a.pot} · en attente de vérification`)); li.append(q); return li; }));
    $('[data-avis]').onsubmit = (e) => {
      e.preventDefault();
      const f = new FormData(e.target);
      ecrire('avis', [{ pot: f.get('pot'), note: Number(f.get('note')), texte: f.get('texte') }, ...stock('avis', [])]);
      e.target.reset(); montrer(); dire('Merci pour la confidence.');
    };
    montrer();

    const alertes = new Set(stock('alertes', []));
    $$('[data-alerte]').forEach((b) => {
      const maj = () => { const on = alertes.has(b.dataset.alerte); b.setAttribute('aria-pressed', on); b.textContent = on ? 'Alerte notée ✓' : 'Me prévenir'; };
      b.onclick = () => { if (!alertes.delete(b.dataset.alerte)) alertes.add(b.dataset.alerte); ecrire('alertes', [...alertes]); maj(); };
      maj();
    });
  }

  // ---------- Simulateur du guide ----------
  const nb = $('#nb');
  if (nb) {
    const maj = () => {
      const g = Math.round(nb.value * 20 * 0.57);
      $('[data-nb]').textContent = nb.value;
      $('[data-simu]').textContent = `Environ ${g} g de sucres par semaine, soit ${Math.max(1, Math.round(g / 6))} morceaux de sucre de 6 g (tartine de 20 g, 57 g de sucres pour 100 g).`;
    };
    nb.oninput = maj; maj();
  }

  $$('[data-lettre]').forEach((f) => { f.onsubmit = (e) => { e.preventDefault(); $('[data-ok]', f).hidden = false; f.reset(); }; });

  // ---------- Apparitions, jauges, boussole ----------
  const allumer = (n) => {
    n.classList.add('vu');
    $$('.jauge', n).forEach(jauge);
    $$('[data-pos]', n).forEach((b) => { b.style.left = b.dataset.pos + '%'; });
  };
  function jauge(j) { $('.j-f', j).style.width = j.dataset.fruit + '%'; $('.j-s', j).style.width = j.dataset.sucre + '%'; }
  if ('IntersectionObserver' in window) {
    const obs = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { allumer(e.target); obs.unobserve(e.target); } }), { threshold: 0.12 });
    $$('.reveal').forEach((n) => obs.observe(n));
    $$('.fiche .jauge').forEach((j) => setTimeout(() => jauge(j), 300));
  } else $$('.reveal').forEach(allumer);

  // ---------- Défilement : thermomètre, fruits, scène de cuisson ----------
  const scene = $('.scene'), etapes = $$('.etapes li'), thermo = $('.thermo b'), val = $('.thermo-val');
  let attente = false;
  function defiler() {
    attente = false;
    const max = document.documentElement.scrollHeight - innerHeight;
    const p = max > 0 ? Math.min(1, scrollY / max) : 0;
    thermo.style.setProperty('--p', p);
    thermo.style.height = p * 100 + '%';
    val.textContent = Math.round(20 + p * 85) + '°';
    document.documentElement.style.setProperty('--y', Math.min(scrollY, 900));
    if (scene) {
      const r = scene.getBoundingClientRect();
      const q = Math.min(0.999, Math.max(0, -r.top / (r.height - innerHeight)));
      const t = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight)));
      $('.thermo').classList.toggle('on', r.top < 80 && r.bottom > innerHeight - 40);
      thermo.style.height = t * 100 + '%';
      val.textContent = Math.round(20 + t * 85) + '°';
      const pas = Math.floor(q * 3);
      scene.dataset.pas = pas;
      etapes.forEach((li, i) => li.classList.toggle('on', i === pas));
    }
  }
  addEventListener('scroll', () => { if (!attente) { attente = true; requestAnimationFrame(defiler); } }, { passive: true });
  addEventListener('resize', defiler);

  lire(); peindre(); defiler();
})();
