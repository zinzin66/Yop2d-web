// Recherche de la page « Je veux faire… » (copié dans la page par generer_recherche_yopd.py ; D = les données).
const T = D.T, $ = id => document.getElementById(id), q = $('q'), res = $('res'), choix = $('choix');
const LANGUE = document.documentElement.lang, SANS_ESPACES = LANGUE === 'zh' || LANGUE === 'ja';
// accents et voyelles arabes enlevés ; lettres qu'on tape de plusieurs façons ramenées à une seule (ı / i, ß / ss, ي / ی, ة / ه…)
const LETTRES = { œ: 'oe', ß: 'ss', ı: 'i', ى: 'ي', ی: 'ي', ک: 'ك', ة: 'ه', ـ: '' };
const norme = s => s.normalize('NFKC').normalize('NFD').replace(/[\u0300-\u036f\u064b-\u065f\u0670\u200c-\u200f]/g, '').normalize('NFC').toLowerCase()
  .replace(/[œßıىیکةـ]/g, c => LETTRES[c]).replace(/[^\p{L}\p{N}\p{M}ー]+/gu, ' ').trim();
const coupe = s => norme(s).split(' ').filter(Boolean);
const uniques = l => [...new Set(l)];
const vides = new Set(coupe(D.vides));
// chinois, japonais : pas d'espaces ; on découpe en cherchant le plus long mot connu (mots proches des idées et petits mots)
const connus = new Set(SANS_ESPACES ? [...vides, ...D.idees.flatMap(i => coupe(i.m))] : []), PLUS_LONG = Math.max(0, ...[...connus].map(m => m.length));
function decoupe(s) {
  const r = [];
  let reste = '';
  const finir = () => { // un morceau inconnu : gardé, sauf la grammaire (hiragana seuls) ou un caractère isolé
    if (reste.length > 1 && !/^[\u3040-\u309f]+$/.test(reste)) r.push(reste);
    reste = '';
  };
  for (let i = 0; i < s.length;) {
    let l = /[a-z0-9]/.test(s[i]) ? s.slice(i).match(/^[a-z0-9]+/)[0].length : Math.min(PLUS_LONG, s.length - i);
    if (!/[a-z0-9]/.test(s[i])) while (l && !connus.has(s.slice(i, i + l))) l--;
    if (l) { finir(); r.push(s.slice(i, i + l)); i += l; } else reste += s[i++];
  }
  finir();
  return r.length ? r : [s];
}
const mots = s => {
  if (SANS_ESPACES) return coupe(s).flatMap(decoupe);
  const l = coupe(s); // arabe : sans l'article (القفز = قفز)
  return LANGUE === 'ar' ? l.map(m => vides.has(m) ? m : m.replace(/^(?:[وفبك]?ال|لل)(?=.{3})/, '')) : l;
};

function uneFaute(a, b) { // une lettre en trop, en moins, changée, ou deux lettres inversées
  if (Math.abs(a.length - b.length) > 1) return false;
  let i = 0, x = a.length, y = b.length;
  while (i < x && i < y && a[i] === b[i]) i++;
  while (x > i && y > i && a[x - 1] === b[y - 1]) { x--; y--; }
  return x - i <= 1 && y - i <= 1 || (x - i === 2 && y - i === 2 && a[i] === b[i + 1] && a[i + 1] === b[i]);
}
function pareil(a, b) { // de 0 (rien à voir) à 1 (le même mot)
  if (a === b) return 1;
  if (SANS_ESPACES) return a.length > 1 && b.includes(a) || b.length > 1 && a.includes(b) ? 0.75 : b.startsWith(a) ? 0.6 : 0;
  const l = Math.min(a.length, b.length), g = Math.max(a.length, b.length);
  if (l >= 3 && a.replace(/[sx]$/, '') === b.replace(/[sx]$/, '')) return 0.95;
  let p = 0;
  while (p < l && a[p] === b[p]) p++;
  if ((p >= 5 && p >= 0.7 * l && p >= g - 3) || (p >= 4 && p === l && p >= g - 2)) return 0.75; // exploser / explosion, saut / sauter
  if (p === a.length && p >= 3) return 0.6;               // mot pas fini d'écrire
  return l >= 5 && uneFaute(a, b) ? 0.6 : 0;
}
[...D.idees, ...D.reglages].forEach(i => { i.mt = mots(i.t).filter(m => !vides.has(m)); i.mm = uniques(mots(i.m)); });
const VERBES = new Set(coupe(T.verbes || '')), PNOM = D.projets.map(p => mots(p.n));

function noter(base, liste, mini = 0) { // base = les idées ou les réglages ; mini : en dessous, deux mots ne se ressemblent pas assez
  const notes = base.map(i => liste.map(m => { const v = Math.max(0, ...i.mt.map(x => pareil(m, x) * 1.2), ...i.mm.map(x => pareil(m, x))); return v < mini ? 0 : v; }));
  // un mot rare (« exploser ») compte plus qu'un mot qu'on trouve partout (« ennemi »)
  const poids = liste.map((m, k) => { const n = notes.filter(v => v[k] >= 0.6).length; return n ? Math.log(1 + base.length / n) : 2.5; });
  const total = poids.reduce((a, b) => a + b, 0);
  return base.map((i, r) => {
    const v = notes[r];
    return { i, note: v.reduce((a, x, k) => a + x * poids[k], 0), part: v.reduce((a, x, k) => a + (x ? poids[k] : 0), 0) / total };
  }).filter(x => x.note > 0).sort((a, b) => b.note - a.note);
}

function el(nom, attrs, ...enfants) {
  const e = document.createElement(nom);
  for (const [k, v] of Object.entries(attrs || {})) k === 'onclick' ? e.onclick = v : e.setAttribute(k, v);
  e.append(...enfants.filter(x => x !== null));
  return e;
}
const gras = s => s.split('**').map((x, k) => k % 2 ? el('strong', {}, x) : x); // **nom d'un bouton**
function fiche(r) {
  return el('div', { class: 'reglage' }, el('b', {}, r.t), el('p', { class: 'chemin' }, '📍 ', ...gras(r.l.join(' → '))), el('p', {}, ...gras(r.x)),
    r.s ? el('p', { class: 'bas' }, '⚠️ ' + T.seulement + ' ', ...gras(r.s)) : null, r.d ? el('p', { class: 'bas' }, r.d) : null);
}
const discord = () => el('a', { href: D.discord }, 'Discord');

// strict : seulement le nœud touché, pas les autres exemples de ses idées
function montrer({ titre, message, idees, noeud = -1, strict, projets, suite, reglages = [], apres }) {
  const ex = new Map(), guides = [], principaux = [], aussi = [], comps = [], objets = [], outils = [];
  if (noeud >= 0) {
    principaux.push(noeud);
    D.noeuds[noeud][2].forEach(p => ex.set(p, [D.noeuds[noeud][0]]));
  }
  (projets || []).forEach(p => ex.has(p) || ex.set(p, []));
  // chacun son tour, pour qu'une 2e idée ait aussi ses exemples
  for (let k = 0; k < 6; k++) idees.forEach(i => { const e = !strict && i.e[k]; if (e) ex.set(e[0], uniques([...(ex.get(e[0]) || []), ...e[1]])); });
  idees.forEach(i => {
    guides.push(...i.g);
    if (strict) return;
    principaux.push(...i.n); aussi.push(...i.a); comps.push(...i.c); objets.push(...i.o); outils.push(...i.u);
  });
  res.replaceChildren();
  if (titre) res.append(el('p', { class: 'pour' }, titre));
  if (message) res.append(el('p', { class: 'tip' }, message, ' ', discord(), '.'));

  const f = noeud >= 0 && D.noeuds[noeud];
  if (f && f[3]) res.append(el('a', { class: 'tuto', href: f[4] }, '🧩 ' + f[0], el('small', {}, ...gras(f[3]))));
  const fiches = () => reglages.length && res.append(el('h2', {}, '⚙️ ' + T.reglage), ...reglages.map(fiche));
  if (!apres) fiches();
  if (!idees.length && noeud < 0 && !(projets || []).length) return; // la réponse est seulement un réglage
  res.append(el('h2', {}, '📘 ' + T.tutos));
  uniques(guides).forEach(g => { const [t, a, s] = D.guides[g]; res.append(el('a', { class: 'tuto', href: a }, s || t, s ? el('small', {}, t) : null)); });
  if (!guides.length) res.append(el('p', { class: 'note' }, T.pas_tuto));

  if (apres) fiches();
  res.append(el('h2', {}, '🎮 ' + T.exemples));
  if (ex.size) {
    res.append(el('p', {}, ...gras(T.ouvrir)));
    res.append(el('div', { class: 'exemples' }, ...[...ex].slice(0, 6).map(([n, quoi]) => {
      const p = D.projets[n];
      return el('article', { class: 'ex' }, el('img', { src: p.v, alt: '', loading: 'lazy', width: 640, height: 360 }),
        el('div', {}, el('b', {}, p.n), el('small', {}, p.t + ' · ' + T.essai.replace('{n}', p.s)),
          quoi.length ? el('p', {}, '👀 ' + T.regarde + ' ', el('strong', {}, quoi.slice(0, 3).join(', '))) : null,
          el('details', {}, el('summary', {}, T.cest_quoi), p.d)));
    })));
  } else res.append(el('p', { class: 'note' }, T.pas_exemple));

  const np = uniques(principaux), na = uniques(aussi).filter(n => !np.includes(n));
  if (np.length + na.length + comps.length + objets.length + outils.length) res.append(el('h2', {}, '🧩 ' + T.noeuds));
  if (np.length + na.length) {
    const bouton = (n, classe) => el('button', { type: 'button', class: classe, onclick: () => aller({ n: D.noeuds[n][0] }) }, D.noeuds[n][0]);
    res.append(el('div', { class: 'noeuds' }, ...np.slice(0, 8).map(n => bouton(n, '')), ...na.slice(0, 5).map(n => bouton(n, 'aussi'))), el('p', { class: 'note' }, T.chercher_noeud));
  }
  const ligne = (texte, l) => l.length && res.append(el('p', {}, texte + (document.dir === 'rtl' ? ' ← ' : ' → '), el('strong', {}, uniques(l).slice(0, 5).join(', '))));
  ligne(T.sans_noeud, comps); ligne(T.ajouter, objets); ligne(T.outil, outils);
  if (suite && suite.length) {
    res.append(el('h2', {}, '💡 ' + T.proches));
    res.append(el('div', { class: 'puces' }, ...suite.map(i => el('button', { type: 'button', onclick: () => aller({ i: i.id }) }, i.i + ' ' + i.t))));
  }
}
const voisines = (deja, plus) => uniques([...plus, ...D.idees.filter(i => i.h === deja[0].h)]).filter(i => !deja.includes(i)).slice(0, 5);

function montrerNoeud(noeud, reglages) {
  const idees = D.idees.filter(i => i.n.includes(noeud));
  montrer({ titre: D.noeuds[noeud][0], idees, noeud, strict: true, reglages, suite: idees.length ? voisines([{ h: idees[0].h }], idees) : [] });
}
const trouverNoeud = nom => D.noeuds.findIndex(x => norme(x[0]) === norme(nom));

// les mots qui comptent. En français, « son » est un petit mot (« son épée »), sauf après un article (« créer un son ») ou à la fin (« couper son »)
const utiles = texte => mots(texte).filter((m, k, l) => !vides.has(m) || LANGUE === 'fr' && m === 'son' && (k === l.length - 1 || /^(un|le|du|mon|ton|ce|au|de)$/.test(l[k - 1])));

function chercher(texte) {
  const liste = uniques(utiles(texte)), noeud = trouverNoeud(texte);
  let trouve = liste.length ? noter(D.idees, liste) : [];
  // les réglages qui répondent à (presque) tous les mots ; les idées qui répondent moins bien qu'eux s'effacent
  const precis = liste.filter(m => !VERBES.has(m)), r = precis.length ? noter(D.reglages, precis, 0.75).filter(x => x.part >= 0.7) : [], reglages = r.filter(x => x.note >= 0.8 * r[0].note && x.part >= r[0].part - 0.05).slice(0, 3).map(x => x.i);
  if (noeud >= 0 && (liste.length !== 1 || !trouve.length)) return montrerNoeud(noeud, reglages);
  if (r.length) trouve = trouve.filter(x => x.part >= r[0].part - 0.05);
  // un projet dont le nom contient tous les mots
  const projets = liste.length ? D.projets.map((p, k) => k).filter(k => liste.every(m => PNOM[k].some(x => pareil(m, x) >= 0.75))) : [];
  if (!trouve.length && !projets.length && !reglages.length) {
    res.replaceChildren(el('p', { class: 'pour' }, T.rien.replace('{q}', texte.trim())), el('p', {}, T.rien2 + ' ', discord(), '.'));
    return false;
  }
  // si aucune idée n'a tous les mots, on ne garde que la meilleure (les autres vont dans « Voir aussi »)
  const tout = trouve.length && trouve[0].part > 0.95;
  const gardees = trouve.filter(x => x.note >= (tout ? 0.75 : 0.95) * trouve[0].note).slice(0, tout ? 3 : 2), sur = projets.length || noeud >= 0 || reglages.length || gardees[0].part >= 0.45;
  const idees = gardees.map(x => x.i), suite = trouve.slice(gardees.length, gardees.length + 4).filter(x => x.note > 0.35 * trouve[0].note).map(x => x.i);
  montrer({ titre: idees.length && sur ? idees.map(i => i.i + ' ' + i.t).join(' · ') : '', message: sur ? '' : T.presque.replace('{q}', texte.trim()), idees, noeud, reglages, projets: projets.slice(0, 2),
    apres: r.length && gardees.length && gardees[0].note > r[0].note,
    suite: idees.length ? voisines(idees, suite) : [] });
}

function afficher() { // ce que dit l'adresse : ?q=mots, ?i=idée, ?r=réglage ou ?n=nœud
  const a = new URLSearchParams(location.search), i = D.idees.find(x => x.id === a.get('i')), r = D.reglages.find(x => x.id === a.get('r')), noeud = a.get('n') ? trouverNoeud(a.get('n')) : -1,
    texte = i ? i.t : r ? r.t : noeud >= 0 ? D.noeuds[noeud][0] : a.get('q') || '';
  if (q.value !== texte && document.activeElement !== q || i || r || noeud >= 0) q.value = texte;
  $('x').hidden = !texte;
  res.hidden = !utiles(texte).length && noeud < 0 && trouverNoeud(texte) < 0 && !i && !r; // rien, ou seulement « je veux faire un jeu »
  choix.hidden = !res.hidden;
  if (i) montrer({ titre: i.i + ' ' + i.t, idees: [i], suite: voisines([i], []) });
  else if (r) montrer({ titre: '', idees: [], reglages: [r] });
  else if (noeud >= 0) montrerNoeud(noeud);
  else if (!res.hidden && chercher(texte) === false) choix.hidden = false;
}
function aller(quoi) { q.blur(); history.pushState(null, '', '?' + new URLSearchParams(quoi)); q.value = ''; afficher(); scrollTo(0, 0); }

let attente;
q.addEventListener('input', () => {
  clearTimeout(attente);
  attente = setTimeout(() => { history.replaceState(null, '', q.value.trim() ? '?' + new URLSearchParams({ q: q.value }) : location.pathname); afficher(); }, 150);
});
q.addEventListener('keydown', e => { if (e.key === 'Enter') q.blur(); }); // le clavier se range
$('x').addEventListener('click', () => { history.pushState(null, '', location.pathname); q.value = ''; afficher(); q.focus(); });
addEventListener('popstate', () => { q.blur(); q.value = ''; afficher(); });
choix.addEventListener('click', e => {
  const lien = e.target.closest('a[data-i], a[data-r]'), b = e.target.closest('button[data-t]');
  if (lien) { e.preventDefault(); aller(lien.dataset.r ? { r: lien.dataset.r } : { i: lien.dataset.i }); }
  if (b) {
    choix.querySelectorAll('.puces button').forEach(x => x.classList.toggle('on', x === b));
    choix.querySelectorAll('.idees > *').forEach(x => x.hidden = b.dataset.t && x.dataset.t !== b.dataset.t);
  }
});
afficher();
