(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const parado = matchMedia('(prefers-reduced-motion: reduce)').matches;
const rede = navigator.connection || {};
// 720p em ecrãs pequenos, dados reduzidos ou ligação fraca. Nos outros, 1080p (e desce sozinho se engasgar).
const leve = () => rede.saveData || /2g|3g/.test(rede.effectiveType || '') || Math.min(innerWidth, screen.width) * Math.min(devicePixelRatio || 1, 2) < 1300;
const poupar = rede.saveData || /(^|-)2g|3g/.test(rede.effectiveType || '');

/* ---------- idioma: guarda a escolha feita à mão ---------- */
$$('[data-lang]').forEach(a => a.addEventListener('click', () => {
  document.cookie = 'lang=' + a.dataset.lang + ';path=/;max-age=31536000;samesite=lax';
  if (location.hash) a.href = a.href.split('#')[0] + location.hash;
}));

/* ---------- topo e menu ---------- */
const topo = $('.top'), hero = $('.hero'), abre = $('.abre');
if (hero) new IntersectionObserver(([x]) => topo.classList.toggle('solido', !x.isIntersecting), { rootMargin: '-72px 0px 0px' }).observe(hero);
const rotulo = abre.textContent;
const menu = on => { document.body.classList.toggle('menu', on); abre.setAttribute('aria-expanded', on); abre.textContent = on ? abre.dataset.fechar : rotulo; };
abre.addEventListener('click', () => menu(!document.body.classList.contains('menu')));
$$('#nav a').forEach(a => a.addEventListener('click', () => menu(false)));
addEventListener('keydown', e => { if (e.key === 'Escape') menu(false); });

/* ---------- vídeo de abertura: só começa depois da página pronta e para fora do ecrã ---------- */
const hv = $('.hero video');
if (hv && !parado && !poupar) addEventListener('load', () => {
  hv.muted = true;
  hv.src = leve() ? hv.dataset.sd : hv.dataset.hd;
  vigia(hv, hv.dataset.sd);
  hv.addEventListener('playing', () => hv.classList.add('on'), { once: true });
  new IntersectionObserver(([x]) => x.isIntersecting && !document.querySelector('dialog[open]') ? hv.play().catch(() => {}) : hv.pause()).observe(hv);
});

/* ---------- prévias da grelha: 6 segundos, sem som, uma de cada vez ---------- */
let atual = null;
const larga = q => { if (!q) return; const v = $('video', q); if (v) { v.pause(); v.classList.remove('on'); } if (atual === q) atual = null; };
const toca = q => {
  if (atual === q) return; larga(atual); atual = q;
  let v = $('video', q);
  if (!v) { v = document.createElement('video'); v.muted = v.loop = v.playsInline = true; v.src = q.dataset.loop; v.addEventListener('playing', () => atual === q && v.classList.add('on')); q.append(v); }
  else if (v.readyState > 2) v.classList.add('on');
  v.play().catch(() => {});
};
const quadros = $$('[data-loop]');
if (quadros.length && !parado && !poupar) {
  if (matchMedia('(hover: hover)').matches) quadros.forEach(q => {
    const c = q.closest('a'); let t;
    c.addEventListener('pointerenter', () => { t = setTimeout(toca, 120, q); });
    c.addEventListener('pointerleave', () => { clearTimeout(t); larga(q); });
  });
  else {
    const vis = new Map();
    const io = new IntersectionObserver(es => {
      es.forEach(x => vis.set(x.target, x.intersectionRatio));
      const [q, r] = [...vis].sort((a, b) => b[1] - a[1])[0];
      r >= .6 ? toca(q) : larga(atual);
    }, { threshold: [0, .6, .85] });
    quadros.forEach(q => io.observe(q));
  }
}

/* ---------- filmes: se a ligação não acompanha, desce para 720p no mesmo ponto ---------- */
function vigia(v, sd) {
  let falhas = 0, t;
  const desce = () => {
    if (v.src.endsWith('-720.mp4')) return;
    const s = v.currentTime; v.src = sd;
    v.addEventListener('loadedmetadata', () => { v.currentTime = s; v.play().catch(() => {}); }, { once: true });
  };
  v.addEventListener('waiting', () => {
    if (v.seeking || v.currentTime < .3) return;
    if (++falhas > 2) return desce();
    clearTimeout(t); t = setTimeout(desce, 2000);
  });
  v.addEventListener('playing', () => clearTimeout(t));
  v.addEventListener('pause', () => clearTimeout(t));
}
$$('.player').forEach(p => {
  const v = $('video', p), b = $('.tocar', p);
  const prepara = () => { if (!v.src) { v.preload = 'auto'; v.src = leve() ? p.dataset.sd : p.dataset.hd; vigia(v, p.dataset.sd); } };
  b.addEventListener('pointerenter', prepara); b.addEventListener('focus', prepara);
  b.addEventListener('click', () => { prepara(); v.controls = true; p.classList.add('a-tocar'); v.play().catch(() => {}); v.focus({ preventScroll: true }); });
  v.addEventListener('play', () => $$('.player video').forEach(o => o !== v && o.pause()));
});

/* ---------- showreel com som ---------- */
const reel = $('#reel');
if (reel) {
  const v = $('video', reel);
  $('[data-reel]').addEventListener('click', () => {
    if (!v.src) { v.src = leve() ? reel.dataset.sd : reel.dataset.hd; vigia(v, reel.dataset.sd); }
    hv && hv.pause(); reel.showModal(); v.play().catch(() => {});
  });
  $('button', reel).addEventListener('click', () => reel.close());
  reel.addEventListener('close', () => { v.pause(); if (hv && hv.src && scrollY < innerHeight) hv.play().catch(() => {}); });
}

/* ---------- processo: a fotografia acompanha a fase que está a ser lida ---------- */
const fases = $$('.fase'), fotos = $$('.fotos img');
if (fases.length) {
  const io = new IntersectionObserver(es => es.forEach(x => {
    if (x.isIntersecting) fotos.forEach((f, i) => f.classList.toggle('on', i === fases.indexOf(x.target)));
  }), { rootMargin: '-45% 0px -45%' });
  fases.forEach(f => io.observe(f));
}

/* ---------- pedido de orçamento (mesmos campos e destino de sempre) ---------- */
const form = $('#briefingForm');
if (form) {
  const MIN = 500, ALTA = 1500, PRAZO = 7;
  const msgs = JSON.parse(form.dataset.msgs), msg = $('#formMsg'), bt = $('[type=submit]', form);
  const tipo = $('#tipoProjeto'), campoData = $('#dataEventoField'), data = $('#dataEvento');
  const verData = () => { const ev = tipo.value === 'evento'; campoData.hidden = !ev; data.required = ev; if (!ev) data.value = ''; };
  tipo.addEventListener('change', verData); verData();
  const qualifica = o => {
    const n = { '500-1500': 500, '1500-3500': 1500, '3500-7000': 3500, 'mais-7000': 7000 }[o] ?? null;
    if (n === null) return { status: 'A Validar', prioridade: 'Baixa', orcamentoFloor: n };
    if (n < MIN) return { status: 'Não Qualificado', prioridade: 'Baixa', orcamentoFloor: n };
    return { status: 'Qualificado', prioridade: n >= ALTA ? 'Alta' : 'Média', orcamentoFloor: n };
  };
  const prazo = d => { if (!d) return ''; const x = new Date(d + 'T00:00:00Z'); x.setUTCDate(x.getUTCDate() + PRAZO); return x.toISOString().slice(0, 10); };
  form.addEventListener('submit', async ev => {
    ev.preventDefault();
    if (form.website.value) { msg.textContent = msgs.media; form.reset(); return; }
    if (bt.disabled) return;
    const dados = Object.fromEntries(new FormData(form)), q = qualifica(dados.orcamento), texto = bt.textContent;
    bt.disabled = true; bt.textContent = form.dataset.enviando; msg.textContent = '';
    try {
      await fetch(form.dataset.endpoint, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...dados, ...q, prazoCombinado: prazo(dados.dataEvento), timestamp: new Date().toISOString() }) });
      msg.textContent = q.prioridade === 'Alta' ? msgs.alta : q.status === 'A Validar' ? msgs.validar : q.status === 'Não Qualificado' ? msgs.baixa : msgs.media;
      form.reset(); verData();
    } catch { msg.textContent = msgs.erro; }
    bt.disabled = false; bt.textContent = texto;
  });
}
})();
