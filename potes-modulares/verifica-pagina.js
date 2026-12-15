// Roda a LOGICA da pagina do visualizador fora do navegador, com um three.js
// e um DOM de mentira, e percorre todas as combinacoes de vista e tampa.
//
// O verifica-malha.js cobre a geometria; este cobre o resto: montagem da cena,
// troca de botao, textos do HUD. Sem isso, um erro em monta() so apareceria no
// navegador de quem abrisse a pagina - e daqui nao da para abrir, porque o
// proxy nao deixa baixar o three.js do CDN.
//
// Uso: node verifica-pagina.js [visualizador.html]
const fs = require('fs');
const src = process.argv[2] || 'visualizador-3d.html';
const html = fs.readFileSync(src, 'utf8');

function V3(x, y, z){ this.x=x||0; this.y=y||0; this.z=z||0;
  this.set = function(a,b,c){ this.x=a; this.y=b; this.z=c; return this; };
  // clone/project existem para a pagina conseguir projetar os rotulos de cota.
  // Nao e a projecao do three.js: e uma linear que PRESERVA a distancia entre
  // pontos diferentes. Tem de preservar, senao toda cota mediria comprimento
  // zero na tela, a pagina esconderia todos os numeros por encolhimento, e o
  // caminho que se quer cobrir - o que decide quais numeros aparecem - nunca
  // rodaria.
  this.clone = function(){ return new V3(this.x, this.y, this.z); };
  // Projecao de camera de verdade: base look-at (frente, direita, cima) e
  // divisao pela profundidade. A primeira versao usava a altura relativa ao Y
  // da camera, o que so acerta quando a camera olha na horizontal - e
  // escondia TODAS as cotas. Nao da para testar enquadramento com uma
  // projecao que ignora para onde a camera aponta.
  this.project = function(){
    const g = global.ANG || 0, cg = Math.cos(g), sg = Math.sin(g);
    const X = {x: this.x * cg + this.z * sg, y: this.y,
               z: -this.x * sg + this.z * cg};
    const P = (global.CAM && global.CAM.position) || {x: 0, y: 120, z: 720};
    const T = global.ALVO || {x: 0, y: 120, z: 0};
    const sub = (a, b) => ({x: a.x-b.x, y: a.y-b.y, z: a.z-b.z});
    const dot = (a, b) => a.x*b.x + a.y*b.y + a.z*b.z;
    const cross = (a, b) => ({x: a.y*b.z - a.z*b.y, y: a.z*b.x - a.x*b.z,
                              z: a.x*b.y - a.y*b.x});
    const norm = a => { const n = Math.hypot(a.x, a.y, a.z) || 1;
                        return {x: a.x/n, y: a.y/n, z: a.z/n}; };
    const f = norm(sub(T, P)), r = norm(cross(f, {x:0,y:1,z:0})), u = cross(r, f);
    const v = sub(X, P), prof = dot(v, f);
    const t = 0.2867, asp = 900 / 500;        // tan(16°), FOV de 32°
    if (prof <= 1){ this.x = 0; this.y = 0; this.z = 2; return this; }
    this.x = dot(v, r) / (prof * t * asp);
    this.y = dot(v, u) / (prof * t);
    this.z = 0.5;
    return this;
  }; }
function Obj(){
  this.children = []; this.position = new V3(); this.renderOrder = 0;
  this.add = function(o){ this.children.push(o); return this; };
  this.remove = function(o){ const i = this.children.indexOf(o); if (i>=0) this.children.splice(i,1); };
}
const malhas = [];
global.THREE = {
  BufferGeometry: function(){
    this.setAttribute = function(){ return this; };
    this.setIndex = function(i){ this.idx = i; return this; };
    this.computeVertexNormals = function(){};
    this.setFromPoints = function(){ return this; };
  },
  Float32BufferAttribute: function(a){ this.array = a; },
  Vector3: V3,
  Plane: function(){},
  Group: Obj,
  Scene: Obj,
  Mesh: function(g, m){ Obj.call(this);
    if (!g) throw new Error('Mesh sem geometria');
    if (!m) throw new Error('Mesh sem material');
    this.geometry = g; malhas.push(this); },
  Line: function(g, m){ Obj.call(this); this.geometry = g; this.material = m; },
  LineBasicMaterial: function(){}, MeshPhysicalMaterial: function(o){ Object.assign(this, o); },
  HemisphereLight: Obj, DirectionalLight: Obj, AmbientLight: Obj,
  PerspectiveCamera: function(){ Obj.call(this); global.CAM = this;
    // o alvo e preciso para montar a base: sem ele nao se sabe para onde a
    // camera aponta, e e o lookAt da pagina que o entrega
    this.lookAt = function(t){ global.ALVO = t; };
    this.updateProjectionMatrix = function(){}; },
  WebGLRenderer: function(){ this.setPixelRatio = function(){}; this.setSize = function(){};
    this.render = function(){}; this.localClippingEnabled = false; },
  DoubleSide: 2
};

// ---- DOM de mentira, so o que a pagina usa ----
const els = {};
let rotulos = [];          // os <span> de cota criados no ultimo monta()
function El(id){
  this.id = id; this.textContent = ''; this.clientWidth = 900; this.clientHeight = 500;
  this.width = 0; this.height = 0; this.handlers = {}; this.style = {};
  this.filhos = [];
  this.appendChild = o => { this.filhos.push(o); return o; };
  Object.defineProperty(this, 'innerHTML', {
    get: () => '', set: v => { if (v === '') this.filhos.length = 0; } });
  this.addEventListener = (n, f) => { this.handlers[n] = f; };
  this.setPointerCapture = () => {};
  this.querySelectorAll = () => this.botoes || [];
  this.setAttribute = (k, v) => { this.attrs = this.attrs || {}; this.attrs[k] = v; };
  this.getAttribute = k => (this.attrs || {})[k];
}
// os botoes reais, lidos do HTML, para clicar em cada um de verdade
function grupo(id, attr){
  const el = new El(id);
  const bloco = html.slice(html.indexOf(`id="${id}"`));
  const fim = bloco.indexOf('</div>');
  el.botoes = [...bloco.slice(0, fim).matchAll(new RegExp(`${attr}="([^"]+)"`, 'g'))].map(m => {
    const b = new El(attr + ':' + m[1]);
    b.setAttribute(attr, m[1]);
    b.closest = () => b;
    return b;
  });
  els[id] = el;
  return el;
}
['g-vista','g-tampa','g-aro','g-cota'].forEach(id =>
  grupo(id, id === 'g-vista' ? 'data-v' : id === 'g-tampa' ? 'data-t'
          : id === 'g-aro' ? 'data-a' : 'data-c'));
['cena','hud-t','hud-d','cotas'].forEach(id => { els[id] = new El(id); });
global.document = {
  getElementById: id => els[id] || new El(id),
  createElement: tag => { const e = new El(tag); rotulos.push(e); return e; }
};
global.window = { matchMedia: () => ({ matches: true }) };
global.matchMedia = global.window.matchMedia;
global.devicePixelRatio = 1;
let quadros = 0, proximoQuadro = null;
// guarda o callback em vez de so contar: com ele da para avancar quadro a
// quadro girando a cena, que e a unica maneira de conferir se as cotas
// continuam legiveis na volta inteira - e nao so no angulo em que a pagina
// abriu.
global.requestAnimationFrame = fn => { quadros++; proximoQuadro = fn; };

const script = html.slice(html.lastIndexOf('<script>') + 8, html.lastIndexOf('</script>'));
new Function('THREE','document','window','matchMedia','devicePixelRatio','requestAnimationFrame',
             script)(global.THREE, global.document, global.window, global.matchMedia, 1,
                     global.requestAnimationFrame);

let ok = quadros > 0;
if (!ok) console.log('FALHA: a pagina nem chegou a desenhar o primeiro quadro');

// clica em cada combinacao de vista x tampa x aro, como um usuario faria
const VISTAS = els['g-vista'].botoes, TAMPAS = els['g-tampa'].botoes, AROS = els['g-aro'].botoes;
console.log('vista x tampa: malhas na cena, COTAS e texto do HUD');
for (const v of VISTAS) for (const t of TAMPAS) for (const a of AROS){
  els['g-vista'].handlers.click({ target: v });
  els['g-tampa'].handlers.click({ target: t });
  malhas.length = 0; rotulos.length = 0;    // so o ultimo monta() conta
  els['g-aro'].handlers.click({ target: a });
  const vv = v.getAttribute('data-v'), tt = t.getAttribute('data-t');
  const n = malhas.length, d = els['hud-d'].textContent, c = rotulos.length;
  const vazio = n === 0, mudo = !d || d.length < 20;
  // Nao basta a cota EXISTIR: ela tem de APARECER. A pagina esconde numero
  // encolhido, colidido ou em cima do HUD, e uma regra dessas calibrada errado
  // apaga a vista inteira sem erro nenhum. Entao conta-se quantos sobraram
  // visiveis depois de poeRotulos().
  const vis = rotulos.filter(e => e.style.display !== 'none').length;
  const semCota = c === 0 || vis === 0;
  if (a.getAttribute('data-a') === '1'){
    if (vazio || mudo || semCota) ok = false;
    console.log(`  ${(vv+' / '+tt).padEnd(22)} ${String(n).padStart(3)} malhas ${String(vis)}/${String(c)} cotas visiveis  ${vazio||mudo||semCota?'FALHA':'ok'}  ${d.slice(0,30)}…`);
  } else if (vazio) { ok = false; console.log(`  ${vv} / ${tt} sem aro: FALHA, cena vazia`); }
}
// AS COTAS NA VOLTA INTEIRA. A pagina esconde numero encolhido, colidido ou
// em cima do HUD; se alguma dessas regras estiver calibrada errado, existe um
// angulo em que a vista fica sem cota nenhuma - e so girando se descobre.
console.log('\ncotas visiveis ao girar, 12 angulos de 30° (minimo aceito: 2)');
for (const v of VISTAS){
  rotulos.length = 0;                 // so os rotulos DESTA vista; o array e
  els['g-vista'].handlers.click({ target: v });   // global e nao se limpa so
  const vv = v.getAttribute('data-v');
  const serie = [];
  let menor = 99, pior = 0;
  for (let g = 0; g < 12; g++){
    global.ANG = g * Math.PI / 6;
    if (proximoQuadro) proximoQuadro();
    const vis = rotulos.filter(e => e.style.display !== 'none').length;
    serie.push(vis);
    if (vis < menor){ menor = vis; pior = g * 30; }
  }
  global.ANG = 0;
  // MINIMO 2. Zero e vista muda; uma so, num angulo qualquer, quer dizer que
  // as regras de esconder estao comendo cota demais. Quando se olha ao longo
  // da fileira os potes se tapam e mostrar menos cota e o certo - por isso o
  // minimo e 2 e nao o total.
  const bom = menor >= 2;
  if (!bom) ok = false;
  console.log(`  ${vv.padEnd(9)} de ${String(rotulos.length).padStart(2)}: ${serie.join(' ')}  ${bom ? 'ok' : `FALHA: so ${menor} aos ${pior}°`}`);
}

// o botao de ocultar cota tem de REALMENTE tirar as cotas - senao o toggle e
// enfeite. Uma conferencia que nunca reprova nao prova nada.
els['g-vista'].handlers.click({ target: VISTAS[0] });
const COTAS = els['g-cota'].botoes;
rotulos.length = 0;
els['g-cota'].handlers.click({ target: COTAS.find(b => b.getAttribute('data-c') === '0') });
const comOculto = rotulos.length;
rotulos.length = 0;
els['g-cota'].handlers.click({ target: COTAS.find(b => b.getAttribute('data-c') === '1') });
const comMostrado = rotulos.length;
const toggleOk = comOculto === 0 && comMostrado > 0;
if (!toggleOk) ok = false;
console.log(`\nbotao de cotas: ocultar -> ${comOculto}, mostrar -> ${comMostrado}  ${toggleOk ? 'ok' : 'FALHA'}`);

console.log('\npagina monta em todas as combinacoes:', ok);
process.exit(ok ? 0 : 1);
