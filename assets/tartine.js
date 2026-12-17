// La tartine : on étale les confitures au doigt ou à la souris.
// Le pain est peint une fois ; une carte d'épaisseur (R = litchi, V = mirabelle, B = groseille) reçoit les coups de couteau ;
// un shader WebGL en tire le relief, la transparence et les reflets. Aucun fichier externe.
(() => {
  'use strict';
  const zone = document.querySelector('[data-tartine]');
  if (!zone) return;
  const toile = zone.querySelector('canvas.t-rendu');
  const gl = toile.getContext('webgl', { antialias: true, premultipliedAlpha: true });
  if (!gl) { zone.classList.add('sans-webgl'); return; }

  const L = 1200, H = 900, l = 480, h = 360; // pain / carte d'épaisseur
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const nouveau = (w, ht) => { const c = document.createElement('canvas'); c.width = w; c.height = ht; return c; };
  let graine = 7;
  const hasard = () => (graine = (graine * 16807) % 2147483647) / 2147483647;

  // ---------- Le pain : une tranche de campagne vue de dessus ----------
  const pain = nouveau(L, H), p = pain.getContext('2d');
  function contour(c, e) {
    // silhouette d'une tranche, à l'échelle e autour du centre
    const pt = (x, y) => [600 + (x - 600) * e, 470 + (y - 470) * e];
    c.beginPath();
    c.moveTo(...pt(150, 330));
    c.bezierCurveTo(...pt(90, 150), ...pt(330, 70), ...pt(600, 82));
    c.bezierCurveTo(...pt(880, 70), ...pt(1120, 150), ...pt(1052, 335));
    c.bezierCurveTo(...pt(1028, 385), ...pt(1012, 440), ...pt(1018, 560));
    c.bezierCurveTo(...pt(1030, 760), ...pt(990, 820), ...pt(880, 826));
    c.bezierCurveTo(...pt(690, 846), ...pt(470, 844), ...pt(300, 828));
    c.bezierCurveTo(...pt(200, 822), ...pt(170, 770), ...pt(186, 580));
    c.bezierCurveTo(...pt(192, 440), ...pt(176, 385), ...pt(150, 330));
    c.closePath();
  }
  function peindrePain() {
    p.save(); p.shadowColor = 'rgba(58,15,46,.35)'; p.shadowBlur = 50; p.shadowOffsetY = 24; p.shadowOffsetX = 14;
    contour(p, 1); p.fillStyle = '#8a4a1c'; p.fill(); p.restore();
    // croûte : grain brun
    p.save(); contour(p, 1); p.clip();
    for (let i = 0; i < 5200; i++) {
      p.fillStyle = hasard() > .5 ? 'rgba(60,24,6,.28)' : 'rgba(206,130,56,.3)';
      p.beginPath(); p.arc(hasard() * L, hasard() * H, 2 + hasard() * 9, 0, 7); p.fill();
    }
    p.restore();
    p.save(); contour(p, .93); p.shadowColor = '#c98a45'; p.shadowBlur = 26; p.fillStyle = '#efd3a0'; p.fill(); p.restore();
    p.save(); contour(p, .925); p.clip();
    const g = p.createRadialGradient(560, 420, 60, 600, 470, 560);
    g.addColorStop(0, '#fbeac6'); g.addColorStop(.75, '#f1d6a2'); g.addColorStop(1, '#dfb473');
    p.fillStyle = g; p.fillRect(0, 0, L, H);
    for (let i = 0; i < 9000; i++) {
      p.fillStyle = hasard() > .48 ? 'rgba(255,248,226,.42)' : 'rgba(176,120,58,.16)';
      p.beginPath(); p.arc(hasard() * L, hasard() * H, 1 + hasard() * 4.5, 0, 7); p.fill();
    }
    // alvéoles : un creux sombre avec sa lèvre éclairée
    for (let i = 0; i < 150; i++) {
      const x = 180 + hasard() * 840, y = 130 + hasard() * 660, r = 5 + hasard() ** 3 * 30, a = hasard() * 3, k = .45 + hasard() * .4;
      p.save(); p.translate(x, y); p.rotate(a); p.scale(1, k);
      p.fillStyle = 'rgba(255,246,220,.75)'; p.beginPath(); p.arc(2, 4, r * 1.08, 0, 7); p.fill();
      const creux = p.createRadialGradient(-r * .25, -r * .3, 1, 0, 0, r);
      creux.addColorStop(0, 'rgba(150,94,40,.62)'); creux.addColorStop(1, 'rgba(198,146,82,.22)');
      p.fillStyle = creux; p.beginPath(); p.arc(0, 0, r, 0, 7); p.fill(); p.restore();
    }
    p.restore();
  }
  peindrePain();

  // Zone où la confiture peut tenir (un peu à l'intérieur de la croûte)
  const limite = nouveau(l, h), lc = limite.getContext('2d');
  lc.scale(l / L, h / H); contour(lc, .945); lc.fillStyle = '#fff'; lc.fill();

  // ---------- La carte d'épaisseur ----------
  const couche = nouveau(l, h), c = couche.getContext('2d', { willReadFrequently: true });
  const COULEUR = { litchi: '255,0,0', mirabelle: '0,255,0', groseille: '0,0,255' };
  let fruit = 'groseille', sale = true;
  function vider() { c.globalCompositeOperation = 'source-over'; c.fillStyle = '#000'; c.fillRect(0, 0, l, h); sale = true; }
  vider();

  const tampon = nouveau(l, h), t = tampon.getContext('2d');
  function touche(x, y, angle) {
    // Un coup de couteau : des filets parallèles, perpendiculaires au geste
    const teinte = COULEUR[fruit], nx = -Math.sin(angle), ny = Math.cos(angle);
    t.clearRect(0, 0, l, h);
    for (let i = -4; i <= 4; i++) {
      const d = i * 5.4 + (Math.random() - .5) * 4, r = 7.5 + Math.random() * 5 - Math.abs(i) * .5;
      const cx = x + nx * d, cy = y + ny * d;
      const g = t.createRadialGradient(cx, cy, 0, cx, cy, r);
      g.addColorStop(0, `rgba(${teinte},${.09 + Math.random() * .12})`); g.addColorStop(1, `rgba(${teinte},0)`);
      t.fillStyle = g; t.fillRect(cx - r, cy - r, r * 2, r * 2);
    }
    t.globalCompositeOperation = 'destination-in'; t.drawImage(limite, 0, 0); t.globalCompositeOperation = 'source-over';
    c.drawImage(tampon, 0, 0);
    sale = true;
  }
  let dernier = null;
  function trait(x, y) {
    if (!dernier) { dernier = [x, y]; touche(x, y, 0); return; }
    const [ax, ay] = dernier, dx = x - ax, dy = y - ay, d = Math.hypot(dx, dy);
    if (d < 1) return;
    const angle = Math.atan2(dy, dx), pas = Math.max(1, Math.floor(d / 4));
    for (let i = 1; i <= pas; i++) touche(ax + dx * i / pas, ay + dy * i / pas, angle);
    dernier = [x, y];
  }

  // ---------- Shader ----------
  const VS = 'attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
  const FS = `precision highp float;
varying vec2 v; uniform sampler2D uPain, uCouche; uniform float uT; uniform vec2 uLum;
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 h22(vec2 p){float n=h21(p);return vec2(n,h21(p+n));}
float bruit(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
// Morceaux : distance au plus proche "grain" d'une grille décalée
vec2 grains(vec2 p){vec2 i=floor(p),f=fract(p);float d=8.,id=0.;
 for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(float(x),float(y)),o=h22(i+g);float dd=length(g+o-f);if(dd<d){d=dd;id=h21(i+g+7.);}}
 return vec2(d,id);}
vec3 poids(vec2 u){vec3 s=texture2D(uCouche,u).rgb*.28;vec2 e=vec2(1.7/480.,1.7/360.);
 s+=(texture2D(uCouche,u+vec2(e.x,0)).rgb+texture2D(uCouche,u-vec2(e.x,0)).rgb+texture2D(uCouche,u+vec2(0,e.y)).rgb+texture2D(uCouche,u-vec2(0,e.y)).rgb)*.12;
 s+=(texture2D(uCouche,u+e).rgb+texture2D(uCouche,u-e).rgb+texture2D(uCouche,u+vec2(e.x,-e.y)).rgb+texture2D(uCouche,u+vec2(-e.x,e.y)).rgb)*.06;return s;}
// épaisseur visible, avec le bord bombé de la confiture, les ondulations et les morceaux
float relief(vec2 u){
 vec3 w=poids(u);float q=w.r+w.g+w.b;if(q<.004)return 0.;vec3 m=w/q;
 float bord=smoothstep(.03,.2,q);
 vec2 p=u*vec2(4.,3.)/3.;
 // sillons laissés par la lame
 float sillon=bruit(vec2(p.x*7.+bruit(p*4.)*3.,p.y*42.))-.5;
 float ond=bruit(p*14.+uT*.05)*.6+bruit(p*37.)*.4;
 vec2 gA=grains(p*vec2(17.,17.)+bruit(p*9.)*.7), gm=grains(p*13.+11.+bruit(p*7.)), gg=grains(p*25.+5.);
 float morc=m.r*(1.-smoothstep(.12,.55,gA.x))*step(.45,gA.y)*.9+m.g*(1.-smoothstep(.15,.6,gm.x))*step(.5,gm.y)+m.b*(1.-smoothstep(.3,.46,gg.x))*step(.62,gg.y)*.8;
 return bord*(.22+.9*min(q,1.)+.16*ond+.16*sillon+.3*morc*smoothstep(.12,.4,q));
}
void main(){
 vec2 e=vec2(2.2/1200.,2.2/900.);
 float z=relief(v), zx=relief(v+vec2(e.x,0))-relief(v-vec2(e.x,0)), zy=relief(v+vec2(0,e.y))-relief(v-vec2(0,e.y));
 vec3 n=normalize(vec3(-zx*3.6,-zy*3.6,1.));
 // le pain, légèrement déformé à travers la confiture
 vec4 fond=texture2D(uPain,v+n.xy*z*.012);
 // ombre portée du bord sur la mie
 float ombre=smoothstep(.05,.6,relief(v-vec2(.007,.011)))*(1.-smoothstep(0.,.25,z));
 fond.rgb*=1.-ombre*.3;
 if(z<.003){gl_FragColor=vec4(fond.rgb*fond.a,fond.a+ombre*.0);return;}
 vec3 w=poids(v);float q=w.r+w.g+w.b;vec3 m=w/max(q,.001);
 vec3 clair=m.r*vec3(1.,.62,.66)+m.g*vec3(1.,.69,.08)+m.b*vec3(.90,.04,.10);
 vec3 fonce=m.r*vec3(.78,.25,.36)+m.g*vec3(.72,.30,.0)+m.b*vec3(.30,.0,.04);
 float opa=m.r*1.25+m.g*1.7+m.b*2.7;
 float ep=clamp(z,0.,1.4);
 vec3 gelee=mix(clair,fonce,smoothstep(.45,1.3,ep));
 float a=clamp(1.-exp(-ep*opa*1.5),0.,1.);
 vec3 col=mix(fond.rgb*mix(vec3(1.),clair,smoothstep(0.,.2,ep)),gelee,a);
 // lumière
 vec3 lum=normalize(vec3(uLum,.75));
 vec3 demi=normalize(lum+vec3(0,0,1));
 float dif=dot(n,lum), spec=max(dot(n,demi),0.);
 col*=.78+.32*dif;
 // la lumière traverse : un halo chaud du côté opposé
 col+=clair*pow(max(dot(n.xy,-lum.xy),0.),1.6)*.5*smoothstep(.1,.5,ep);
 float mouille=smoothstep(.04,.2,ep);
 col+=vec3(1.,.96,.9)*(pow(spec,90.)*1.15+pow(spec,22.)*.16)*mouille;
 col+=vec3(1.)*pow(1.-n.z,2.)*.22*mouille;
 col+=vec3(1.)*step(.985,h21(floor(v*vec2(600.,450.))))*pow(spec,8.)*.5*m.b;
 float al=max(fond.a,smoothstep(0.,.03,z));
 gl_FragColor=vec4(col*al,al);
}`;
  function compiler(type, src) {
    const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { console.error(gl.getShaderInfoLog(s)); return null; }
    return s;
  }
  const prog = gl.createProgram(), vs = compiler(gl.VERTEX_SHADER, VS), fs = compiler(gl.FRAGMENT_SHADER, FS);
  if (!vs || !fs) { zone.classList.add('sans-webgl'); return; }
  gl.attachShader(prog, vs); gl.attachShader(prog, fs); gl.linkProgram(prog); gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const a = gl.getAttribLocation(prog, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
  function texture(unite, source) {
    const tx = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unite); gl.bindTexture(gl.TEXTURE_2D, tx);
    [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([k, v]) => gl.texParameteri(gl.TEXTURE_2D, k, v));
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, source);
    return tx;
  }
  texture(0, pain);
  const tCouche = texture(1, couche);
  gl.uniform1i(gl.getUniformLocation(prog, 'uPain'), 0);
  gl.uniform1i(gl.getUniformLocation(prog, 'uCouche'), 1);
  const uT = gl.getUniformLocation(prog, 'uT'), uLum = gl.getUniformLocation(prog, 'uLum');

  let lum = [-.55, -.65], cible = [-.55, -.65], visible = false, anim = 0;
  function dessiner(ms) {
    anim = 0;
    const w = Math.round(toile.clientWidth * Math.min(devicePixelRatio || 1, 1.6)), ht = Math.round(w * .75);
    if (toile.width !== w) { toile.width = w; toile.height = ht; }
    gl.viewport(0, 0, toile.width, toile.height);
    if (sale) { gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tCouche); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, couche); sale = false; }
    lum = lum.map((x, i) => x + (cible[i] - x) * .08);
    gl.uniform1f(uT, calme ? 0 : ms / 1000);
    gl.uniform2f(uLum, lum[0], lum[1]);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (visible) anim = requestAnimationFrame(dessiner);
  }
  const relancer = () => { if (!anim) anim = requestAnimationFrame(dessiner); };

  // ---------- Gestes ----------
  const invite = zone.querySelector('.t-invite'), fin = zone.querySelector('.t-fin'), jauge = zone.querySelector('.t-jauge b'), taux = zone.querySelector('.t-taux');
  let presse = false, auto = 0;
  const pos = (e) => { const r = toile.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * l, (e.clientY - r.top) / r.height * h]; };
  const stop = () => { cancelAnimationFrame(auto); auto = 0; };
  toile.addEventListener('pointerdown', (e) => { stop(); presse = true; dernier = null; toile.setPointerCapture(e.pointerId); invite.hidden = true; trait(...pos(e)); relancer(); });
  toile.addEventListener('pointermove', (e) => {
    const r = toile.getBoundingClientRect();
    cible = [-.55 + ((e.clientX - r.left) / r.width - .5) * .8, -.65 + ((e.clientY - r.top) / r.height - .5) * .8];
    if (presse) { const fins = e.getCoalescedEvents?.() ?? []; (fins.length ? fins : [e]).forEach((x) => trait(...pos(x))); relancer(); }
  });
  const lacher = () => { if (!presse) return; presse = false; dernier = null; mesurer(); };
  toile.addEventListener('pointerup', lacher);
  toile.addEventListener('pointercancel', lacher);

  // Part de la mie couverte
  const mie = lc.getImageData(0, 0, l, h).data;
  function mesurer() {
    const d = c.getImageData(0, 0, l, h).data;
    let total = 0, pris = 0, parFruit = [0, 0, 0];
    for (let i = 0; i < d.length; i += 4 * 7) {
      if (mie[i + 3] < 128) continue;
      total++;
      if (d[i] + d[i + 1] + d[i + 2] > 36) { pris++; parFruit[0] += d[i]; parFruit[1] += d[i + 1]; parFruit[2] += d[i + 2]; }
    }
    const part = Math.min(100, Math.round(pris / total * 118));
    jauge.style.width = part + '%';
    taux.textContent = part + ' %';
    if (part >= 45) {
      const noms = ['litchi', 'mirabelle', 'groseille'], somme = parFruit[0] + parFruit[1] + parFruit[2];
      const present = noms.filter((_, i) => parFruit[i] / somme > .16);
      const gagnant = noms[parFruit.indexOf(Math.max(...parFruit))];
      zone.querySelector('.t-titre').textContent = present.length === 3 ? 'Les trois confidences sur une tartine.' : present.length === 2 ? `Accord ${present[0]} et ${present[1]}. Gardez-le pour vous.` : `Tartine de ${gagnant}. Il ne manque que vous.`;
      zone.querySelectorAll('.t-fin [data-ajouter]').forEach((b) => { b.hidden = !present.includes(b.dataset.ajouter) && b.dataset.ajouter !== gagnant; });
      fin.classList.add('on');
    } else fin.classList.remove('on');
  }

  // Coup de couteau automatique (invitation, ou bouton « Étaler pour moi »)
  function etalerSeul(passes, duree) {
    stop(); dernier = null; invite.hidden = true;
    const debut = performance.now();
    const chemin = (k) => {
      const rang = k * passes, i = Math.floor(rang), f = rang - i;
      const y = 80 + (i + .5) * (220 / passes) + Math.sin(f * 7 + i) * 14;
      const x = i % 2 ? 390 - f * 300 : 90 + f * 300;
      return [x, y];
    };
    let fait = 0;
    const pas = (ms) => {
      const k = Math.min(.999, (ms - debut) / duree);
      while (fait < k) { fait += .006; const i = Math.floor(fait * passes); if (i !== Math.floor((fait - .006) * passes)) dernier = null; trait(...chemin(Math.min(fait, .999))); }
      relancer();
      if (k < .999) auto = requestAnimationFrame(pas); else { dernier = null; if (passes > 2) mesurer(); }
    };
    auto = requestAnimationFrame(pas);
  }

  zone.querySelectorAll('[data-fruit-t]').forEach((b) => { b.onclick = () => {
    fruit = b.dataset.fruitT;
    zone.querySelectorAll('[data-fruit-t]').forEach((x) => x.setAttribute('aria-pressed', x === b));
  }; });
  zone.querySelector('[data-t-auto]').onclick = () => etalerSeul(6, calme ? 1 : 2200);
  zone.querySelector('[data-t-vider]').onclick = () => { stop(); vider(); mesurer(); relancer(); invite.hidden = false; };

  let invitee = false;
  new IntersectionObserver(([e]) => {
    visible = e.isIntersecting;
    if (visible) { relancer(); if (!invitee && e.intersectionRatio > .4) { invitee = true; etalerSeul(1, calme ? 1 : 1100); setTimeout(() => { invite.hidden = false; }, 1300); } }
  }, { threshold: [0, .45] }).observe(toile);
  addEventListener('resize', relancer);
  relancer();
})();
