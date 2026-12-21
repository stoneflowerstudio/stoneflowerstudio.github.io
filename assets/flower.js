/* Stone Flower Studio: the stone flower on the home page */
class SFSFlower {
  constructor() { this.state = {}; this.props = {}; }
  setState(o) { Object.assign(this.state, o); if (this.onState) this.onState(); }
  k() { return {
    PETALS: [{"l":0,"a":-90,"p":[["#0A5E4B",0.0,0.0,-0.3282,-0.3712,0.0,-0.7421],["#1C8E70",0.0,0.0,0.0,-0.7421,0.3279,-0.3712]],"g":[[-0.1494,-0.1938,-0.0002,-0.3783,0.1498,-0.1939],[-0.1961,-0.2674,0.0,-0.5147,0.1962,-0.2676],[-0.2344,-0.3342,-0.0001,-0.636,0.2341,-0.3346]],"t":[0.0,-0.7421]},{"l":0,"a":-18,"p":[["#0A5E4B",0.0,0.0,0.2516,-0.4268,0.7057,-0.2293],["#1C8E70",0.0,0.0,0.7057,-0.2293,0.4544,0.1972]],"g":[[0.1382,-0.202,0.3598,-0.1171,0.2307,0.0826],[0.1937,-0.2692,0.4895,-0.159,0.3151,0.1039],[0.2454,-0.3262,0.6049,-0.1966,0.3906,0.1193]],"t":[0.7057,-0.2293]},{"l":0,"a":54,"p":[["#0A5E4B",-0.0,0.0,0.4837,0.1074,0.4362,0.6003],["#1C8E70",-0.0,0.0,0.4362,0.6003,-0.0471,0.4931]],"g":[[0.2348,0.069,0.2225,0.306,-0.0072,0.245],[0.3158,0.1011,0.3025,0.4164,-0.0014,0.3318],[0.3861,0.1326,0.3739,0.5145,0.0073,0.4083]],"t":[0.4362,0.6003]},{"l":0,"a":126,"p":[["#0A5E4B",0.0,-0.0,0.0473,0.4932,-0.4362,0.6003],["#1C8E70",0.0,-0.0,-0.4362,0.6003,-0.4835,0.1076]],"g":[[0.007,0.2446,-0.2223,0.3062,-0.2352,0.0688],[0.0015,0.3316,-0.3025,0.4164,-0.316,0.1012],[-0.0068,0.4082,-0.3738,0.5146,-0.3861,0.1331]],"t":[-0.4362,0.6003]},{"l":0,"a":198,"p":[["#0A5E4B",0.0,0.0,-0.4544,0.1974,-0.7057,-0.2293],["#1C8E70",0.0,0.0,-0.7057,-0.2293,-0.2517,-0.4266]],"g":[[-0.2305,0.0822,-0.3599,-0.1168,-0.1381,-0.2024],[-0.3149,0.1039,-0.4895,-0.1591,-0.1939,-0.2693],[-0.3903,0.1196,-0.6049,-0.1965,-0.2459,-0.3261]],"t":[-0.7057,-0.2293]},{"l":1,"a":-54,"p":[["#13866A",0.0,0.0,-0.0593,-0.381,0.3215,-0.4425],["#36C29A",0.0,0.0,0.3215,-0.4425,0.3807,-0.0614]],"g":[[-0.0158,-0.1896,0.1639,-0.2256,0.1852,-0.0436],[-0.0146,-0.2573,0.2229,-0.3069,0.2493,-0.0656],[-0.0106,-0.3172,0.2756,-0.3793,0.3049,-0.088]],"t":[0.3215,-0.4425]},{"l":1,"a":18,"p":[["#13866A",-0.0,0.0,0.344,-0.1741,0.5201,0.169],["#36C29A",-0.0,0.0,0.5201,0.169,0.176,0.3431]],"g":[[0.1754,-0.0736,0.2652,0.0862,0.0987,0.1627],[0.2402,-0.0934,0.3607,0.1172,0.1394,0.2168],[0.2984,-0.1081,0.4459,0.1449,0.1779,0.2628]],"t":[0.5201,0.169]},{"l":1,"a":90,"p":[["#13866A",-0.0,0.0,0.2719,0.2734,0.0,0.5469],["#36C29A",-0.0,0.0,0.0,0.5469,-0.2719,0.2734]],"g":[[0.1242,0.1441,0.0,0.2789,-0.1242,0.1441],[0.1631,0.1996,0.0,0.3793,-0.1631,0.1996],[0.195,0.2504,0.0,0.4688,-0.195,0.2504]],"t":[0.0,0.5469]},{"l":1,"a":162,"p":[["#13866A",0.0,-0.0,-0.176,0.3431,-0.5201,0.169],["#36C29A",0.0,-0.0,-0.5201,0.169,-0.344,-0.1741]],"g":[[-0.0987,0.1627,-0.2652,0.0862,-0.1754,-0.0736],[-0.1394,0.2168,-0.3607,0.1172,-0.2402,-0.0934],[-0.1779,0.2628,-0.4459,0.1449,-0.2984,-0.1081]],"t":[-0.5201,0.169]},{"l":1,"a":234,"p":[["#13866A",0.0,0.0,-0.3807,-0.0614,-0.3215,-0.4425],["#36C29A",0.0,0.0,-0.3215,-0.4425,0.0593,-0.381]],"g":[[-0.1852,-0.0436,-0.1639,-0.2256,0.0158,-0.1896],[-0.2493,-0.0656,-0.2229,-0.3069,0.0146,-0.2573],[-0.3049,-0.088,-0.2756,-0.3793,0.0106,-0.3172]],"t":[-0.3215,-0.4425]}],
    BG: { dark: ['#0B0F0D', '#0B0F0D', '#0A1214', '#11110C', '#11110C', '#0B0F0D'], light: ['#E3EAE5', '#E3EAE5', '#DEE8E7', '#E9E5DA', '#E9E5DA', '#E3EAE5'] }
  }; }
  reduce() { return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches); }
  theme() { return this.state.theme ?? this.props.theme ?? 'dark'; }
  goTo(i) {
    var el = this.scroller; if (!el) return;
    var s = el.querySelectorAll('[data-sec]')[i];
    if (s) el.scrollTo({ top: i ? s.offsetTop - 70 : 0, behavior: this.reduce() ? 'auto' : 'smooth' });
  }
  handleScroll() {
    var el = this.scroller; if (!el) return;
    this.sy = el.scrollTop; this.vh = el.clientHeight;
    if (this.reduce()) this.frame();
    var y = el.scrollTop + el.clientHeight * 0.5, i = 0;
    el.querySelectorAll('[data-sec]').forEach(function (s, k) { if (s.offsetTop <= y) i = k; });
    var seen = 0, lim = el.scrollTop + el.clientHeight * 0.9;
    el.querySelectorAll('[data-sec]').forEach(function (s, k) { if (s.offsetTop < lim) seen = k; });
    seen = Math.max(seen, this.state.seen ?? 0);
    if (i !== (this.state.idx ?? 0) || seen !== (this.state.seen ?? 0)) this.setState({ idx: i, seen: seen });
  }
  attachCanvas(el) {
    if (el === this.cv) return;
    this.cv = el;
    if (!el) { cancelAnimationFrame(this.raf); return; }
    var K = this.k(), self = this;
    this.petals = K.PETALS.map(function (p) {
      return { l: p.l, a: p.a * Math.PI / 180, ridge: p.l ? '#A8F0D9' : '#6FD9B8',
        polys: p.p.map(function (q) { var path = new Path2D(); path.moveTo(q[1], q[2]); for (var j = 3; j < q.length; j += 2) path.lineTo(q[j], q[j + 1]); path.closePath(); return { c: q[0], path: path }; }),
        gro: p.g.map(function (g) { var path = new Path2D(); path.moveTo(g[0], g[1]); for (var j = 2; j < g.length; j += 2) path.lineTo(g[j], g[j + 1]); return path; }),
        tip: p.t };
    });
    this.sparks = [];
    for (var s = 0; s < 70; s++) this.sparks.push({ x: Math.random(), y: Math.random(), v: 0.004 + Math.random() * 0.01, ph: Math.random() * 6.28, s: 1 + Math.random() * 1.6 });
    this.t0 = performance.now();
    this.cur = null; this.rot = 0;
    this.loopFn = this.loopFn || function () { self.frame(); if (!self.reduce() && self.cv) self.raf = requestAnimationFrame(self.loopFn); };
    if (window.matchMedia && !this.mq) {
      this.mq = window.matchMedia('(prefers-reduced-motion: reduce)');
      this.onMq = function () { cancelAnimationFrame(self.raf); self.loopFn(); };
      this.mq.addEventListener('change', this.onMq);
    }
    this.loopFn();
  }
  replayFx() { this.t0 = performance.now(); if (this.reduce()) this.frame(); }
  componentDidUpdate() { if (this.reduce() && this.cv) this.frame(); }
  componentWillUnmount() { cancelAnimationFrame(this.raf); if (this.mq) this.mq.removeEventListener('change', this.onMq); }
  frame() {
    var c = this.cv; if (!c || !this.petals) return;
    var K = this.k(), w = c.clientWidth, h = c.clientHeight, dpr = window.devicePixelRatio || 1;
    if (c.width !== Math.round(w * dpr) || c.height !== Math.round(h * dpr)) { c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); }
    var ctx = c.getContext('2d'); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, w, h);
    var reduce = this.reduce(), now = performance.now(), T = reduce ? 99 : (now - this.t0) / 1000, t = reduce ? 0 : now / 1000;
    var theme = this.theme(), light = theme === 'light';
    var clamp = function (v) { return v < 0 ? 0 : v > 1 ? 1 : v; };
    var eo = function (v) { return 1 - Math.pow(1 - v, 3); };
    var eio = function (v) { return v < .5 ? 4 * v * v * v : 1 - Math.pow(-2 * v + 2, 3) / 2; };
    var back = function (v) { var s1 = 1.5; return 1 + (s1 + 1) * Math.pow(v - 1, 3) + s1 * Math.pow(v - 1, 2); };
    var hex = function (x) { return [parseInt(x.substr(1, 2), 16), parseInt(x.substr(3, 2), 16), parseInt(x.substr(5, 2), 16)]; };
    var mix = function (a, b, k) { var A = hex(a), B = hex(b); return 'rgb(' + Math.round(A[0] + (B[0] - A[0]) * k) + ',' + Math.round(A[1] + (B[1] - A[1]) * k) + ',' + Math.round(A[2] + (B[2] - A[2]) * k) + ')'; };
    // flower sits in the hero slot, then slides into the corner and turns one petal per screen as you scroll
    var sy = this.sy || 0, vh = this.vh || h, cvr = c.getBoundingClientRect();
    var hx = w * 0.74, hy = h * 0.45, hR = Math.min(w, h) * 0.5;
    if (this.slot) { var sr = this.slot.getBoundingClientRect(); hx = sr.left + sr.width / 2 - cvr.left; hy = sr.top + sr.height / 2 - cvr.top + sy; hR = Math.min(sr.width, sr.height) * 0.7; }
    var dR = Math.min(96, Math.min(w, h) * 0.11), dk = dR * 0.78 + 28;
    var pr = eio(clamp(sy / Math.max(240, hy)));
    var tp = { x: hx + (w - dk - hx) * pr, y: hy + (h - dk - hy) * pr, R: hR + (dR - hR) * pr };
    if (!this.cur) this.cur = Object.assign({}, tp);
    var cur = this.cur; ['x', 'y', 'R'].forEach(function (q) { cur[q] += (tp[q] - cur[q]) * (reduce ? 1 : 0.16); });
    var rotT = sy / vh * 72 * Math.PI / 180; this.rot += (rotT - this.rot) * (reduce ? 1 : 0.1);
    if (light) {
      // soft malachite banding instead of sparks: wavy rings drifting slowly, a touch of parallax on scroll
      var rings = [[w * 0.08, h * 1.08 - sy * 0.08, 18, 62], [w * 1.04, -h * 0.12 - sy * 0.05, 11, 54]];
      for (var rg = 0; rg < rings.length; rg++) {
        var bx = rings[rg][0], by = rings[rg][1], n = rings[rg][2], step = rings[rg][3];
        for (var b = 0; b < n; b++) {
          var rr = 90 + b * step, strong = b % 4 === 0;
          ctx.beginPath();
          for (var a2 = 0; a2 <= 120; a2++) {
            var th = a2 / 120 * 6.2832;
            var wob = 1 + 0.045 * Math.sin(th * 3 + b * 0.6 + t * 0.12 + rg) + 0.025 * Math.sin(th * 7 - b * 1.1 - t * 0.08);
            var X = bx + Math.cos(th) * rr * wob * 1.2, Y = by + Math.sin(th) * rr * wob;
            if (a2) ctx.lineTo(X, Y); else ctx.moveTo(X, Y);
          }
          ctx.closePath();
          ctx.lineWidth = strong ? 2.4 : 1;
          ctx.strokeStyle = strong ? '#0F5A45' : '#2E9A79';
          ctx.globalAlpha = strong ? 0.11 : 0.07;
          ctx.stroke();
        }
      }
      var vg = ctx.createRadialGradient(cur.x, cur.y, 0, cur.x, cur.y, Math.max(w, h) * 0.6);
      vg.addColorStop(0, 'rgba(255,255,255,.55)'); vg.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.globalAlpha = 1; ctx.fillStyle = vg; ctx.fillRect(0, 0, w, h);
    } else {
      ctx.fillStyle = '#7FE0C2';
      for (var i = 0; i < this.sparks.length; i++) {
        var sp = this.sparks[i], yy = ((sp.y - t * sp.v - sy * 0.00015 * sp.v * 100) % 1 + 1) % 1;
        ctx.globalAlpha = 0.32 * (0.5 + 0.5 * Math.sin(t * 1.3 + sp.ph));
        ctx.fillRect(sp.x * w, yy * h, sp.s, sp.s);
      }
    }
    var R = cur.R, cx = cur.x, cy = cur.y, ks = R / 300;
    // alive: slow breathing, a gentle sway, and layers drifting on their own for depth
    var breath = reduce ? 1 : 1 + 0.014 * Math.sin(t * 1.1);
    var sway = reduce ? 0 : 0.035 * Math.sin(t * 0.55);
    var dx = reduce ? 0 : Math.cos(t * 0.4), dy = reduce ? 0 : Math.sin(t * 0.4) * 0.6;
    // entrance: fade in a closed stone bud, cracks glow along the ridges, then it opens
    var fade = eo(clamp(T / 0.6)), crack = clamp((T - 0.5) / 0.6), crackOff = clamp((T - 1.6) / 0.6);
    var stoneD = light ? '#8E9894' : '#2A3330', stoneL = light ? '#B4BCB8' : '#3E4945';
    ctx.save(); ctx.translate(cx, cy);
    var sweep = t * 0.5;
    for (var p = 0; p < this.petals.length; p++) {
      var pe = this.petals[p], i5 = p % 5;
      var start = pe.l === 0 ? 1.1 + i5 * 0.07 : 1.45 + i5 * 0.07;
      var e = eio(clamp((T - start) / 1.3));
      var col = eo(clamp((T - start - 0.2) / 1.0));
      var bud = 0.34 + (pe.l === 0 ? 0 : 0.06);
      var scl = (bud + (1 - bud) * e) * breath * (0.92 + 0.08 * fade);
      var depth = pe.l === 0 ? 0.012 : 0.028;
      ctx.save();
      ctx.translate(dx * depth * R, dy * depth * R);
      ctx.rotate(this.rot + sway * (pe.l === 0 ? 1 : 1.4) + (1 - e) * -0.7);
      ctx.scale(R * scl, R * scl);
      ctx.globalAlpha = fade;
      if (pe.l === 0) { ctx.shadowColor = light ? 'rgba(22,33,29,.28)' : 'rgba(0,0,0,.55)'; ctx.shadowBlur = 26 * ks; ctx.shadowOffsetY = 10 * ks; }
      for (var j = 0; j < pe.polys.length; j++) { ctx.fillStyle = col >= 1 ? pe.polys[j].c : mix(j ? stoneL : stoneD, pe.polys[j].c, col); ctx.fill(pe.polys[j].path); }
      ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0;
      if (!reduce && T > 2.8) {
        var sh = Math.pow(Math.max(0, Math.cos(pe.a + this.rot - sweep)), 8) * 0.14;
        if (sh > 0.005) { ctx.globalAlpha = sh; ctx.fillStyle = '#FFFFFF'; for (var j2 = 0; j2 < pe.polys.length; j2++) ctx.fill(pe.polys[j2].path); }
      }
      ctx.strokeStyle = '#06392E'; ctx.lineWidth = 3 / 256; ctx.globalAlpha = fade * 0.5 * col;
      for (var g = 0; g < pe.gro.length; g++) ctx.stroke(pe.gro[g]);
      var glowK = crack * (1 - crackOff);
      if (glowK > 0) {
        ctx.globalAlpha = fade * glowK; ctx.strokeStyle = '#FFC233'; ctx.lineWidth = 4 / 256; ctx.shadowColor = '#FFB400'; ctx.shadowBlur = 14; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(pe.tip[0] * crack, pe.tip[1] * crack); ctx.stroke();
        ctx.shadowBlur = 0;
      }
      ctx.strokeStyle = pe.ridge; ctx.lineWidth = 2 / 256; ctx.globalAlpha = fade * 0.6 * col;
      ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(pe.tip[0], pe.tip[1]); ctx.stroke();
      ctx.restore();
    }
    // glowing heart: a warm spark from the start that blooms with the petals
    var hE = clamp((T - 0.5) / 2.2);
    if (hE > 0) {
      var pulse = reduce ? 1 : 0.93 + 0.07 * Math.sin(t * 1.8);
      ctx.save(); ctx.rotate(this.rot + sway * 1.6);
      var hs = R * (0.45 + 0.55 * back(clamp((T - 1.9) / 0.8))) * breath; ctx.scale(hs, hs);
      var gr = ctx.createRadialGradient(0, 0, 0, 0, 0, 0.425);
      gr.addColorStop(0, 'rgba(255,209,102,.95)'); gr.addColorStop(0.35, 'rgba(255,180,0,.55)'); gr.addColorStop(1, 'rgba(255,180,0,0)');
      ctx.globalAlpha = fade * eo(hE) * pulse; ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(0, 0, 0.425, 0, 6.283); ctx.fill();
      ctx.globalAlpha = fade * clamp((T - 1.9) / 0.4);
      var pent = function (r, cl) { ctx.beginPath(); for (var v = 0; v < 5; v++) { var aa = (-90 + 72 * v) * Math.PI / 180; ctx[v ? 'lineTo' : 'moveTo'](Math.cos(aa) * r, Math.sin(aa) * r); } ctx.closePath(); ctx.fillStyle = cl; ctx.fill(); };
      pent(0.125, '#FFB400'); pent(0.069, '#FFE29A');
      ctx.restore();
    }
    ctx.restore(); ctx.globalAlpha = 1;
  }
}

(function () {
  var cv = document.getElementById('sfs-flower'); if (!cv) return;
  var f = new SFSFlower(), root = document.documentElement;
  var secs = function () { return document.querySelectorAll('[data-sec]'); };
  // window scroll stands in for the prototype's scroll container
  f.scroller = {
    get scrollTop() { return window.scrollY; }, get clientHeight() { return window.innerHeight; },
    querySelectorAll: function (s) { return document.querySelectorAll(s); },
    scrollTo: function (o) { window.scrollTo(o); }
  };
  f.slot = document.getElementById('sfs-slot');
  f.props.theme = root.getAttribute('data-theme') || 'dark';
  var navs = document.querySelectorAll('[data-go]');
  f.onState = function () {
    var idx = f.state.idx || 0, seen = f.state.seen || 0;
    secs().forEach(function (s, k) { if (k <= seen) s.classList.remove('pre'); });
    navs.forEach(function (a) { a.classList.toggle('on', +a.getAttribute('data-go') === idx); });
    document.body.style.backgroundColor = f.k().BG[f.theme()][idx];
    f.componentDidUpdate();
  };
  window.addEventListener('scroll', function () { f.handleScroll(); }, { passive: true });
  window.addEventListener('resize', function () { f.handleScroll(); });
  document.addEventListener('sfs-theme', function () { f.props.theme = root.getAttribute('data-theme'); f.onState(); });
  var rp = document.getElementById('sfs-replay'); if (rp) rp.addEventListener('click', function () { f.goTo(0); f.replayFx(); });
  f.attachCanvas(cv);
  f.handleScroll(); f.onState();
})();
