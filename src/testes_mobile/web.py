"""Página da bancada de assistência técnica (sem CDN, sem rede externa)."""
import json

from .core import TELA_DEMO


def pagina_html():
    tela_json = json.dumps(TELA_DEMO, ensure_ascii=False, indent=2)
    return _PAGINA.replace("__TELA_JSON__", tela_json)


_PAGINA = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 738 · Testes Mobile — bancada de assistência</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: Verdana, Geneva, sans-serif; color: #f4ead2;
         background: #4a3421; }
  /* tampo da bancada: madeira escura com veio */
  .bancada { min-height: 100vh; padding: 26px 30px 40px;
    background:
      repeating-linear-gradient(93deg, rgba(0,0,0,.14) 0 2px, transparent 2px 90px),
      linear-gradient(180deg, #5d4128, #4a3421 60%, #3c2a19); }
  header { display: flex; align-items: baseline; gap: 16px; flex-wrap: wrap; }
  h1 { margin: 0; font-size: 30px; letter-spacing: .5px; }
  h1 .os { background: #d9a441; color: #33240f; padding: 2px 10px; border-radius: 3px;
           font-size: 15px; vertical-align: middle; transform: rotate(-2deg);
           display: inline-block; }
  .slogan { color: #e6d3ab; margin: 4px 0 18px; font-size: 15px; }
  /* tapete antiestático verde com grade milimétrica */
  .tapete { position: relative; border-radius: 14px; padding: 34px 26px 22px;
    background:
      repeating-linear-gradient(0deg, rgba(255,255,255,.05) 0 1px, transparent 1px 28px),
      repeating-linear-gradient(90deg, rgba(255,255,255,.05) 0 1px, transparent 1px 28px),
      #1d5c4d;
    box-shadow: inset 0 0 0 3px #144236, 0 14px 30px rgba(0,0,0,.45); }
  .tapete::before { content: "TAPETE ANTIESTÁTICO · ESD SAFE"; position: absolute;
    top: 9px; left: 16px; font-size: 10px; letter-spacing: 2px; color: #9fd3bd; }
  .prateleira { display: flex; align-items: flex-end; gap: 20px; overflow-x: auto;
    padding: 46px 6px 4px; position: relative; }
  .aparelho { flex: 0 0 auto; text-align: center; cursor: pointer; position: relative; }
  .celular { margin: 0 auto; background: #14181c; border-radius: 16px; padding: 7px;
    box-shadow: 0 10px 18px rgba(0,0,0,.5), inset 0 0 0 2px #2c343c; }
  .tela { border-radius: 10px; overflow: hidden; background: #fdfdf8; color: #222;
    text-align: left; font-size: 9.5px; line-height: 1.35; }
  .tela .barra { padding: 5px 7px; font-weight: bold; color: #fff; font-size: 10px; }
  .barra.reprovado { background: #c0392b; }
  .barra.aprovado { background: #2e9e6b; }
  .barra.ressalvas { background: #d9a441; color: #33240f; }
  .tela ul { margin: 0; padding: 6px 7px 8px 16px; }
  .tela li { margin-bottom: 4px; }
  .tela .limpo { padding: 8px 7px; color: #2e7d32; font-weight: bold; }
  /* etiqueta de serviço amarrada no aparelho */
  .etiqueta { display: inline-block; margin-top: 12px; background: #f7efcf; color: #4a3a17;
    padding: 7px 10px 6px; border-radius: 3px; font-size: 11px; max-width: 168px;
    transform: rotate(-1.6deg); box-shadow: 0 4px 8px rgba(0,0,0,.35);
    border-top: 3px dashed #c9b678; }
  .etiqueta b { display: block; font-size: 12px; }
  .carimbo { display: inline-block; margin-top: 4px; padding: 1px 7px; font-weight: bold;
    border: 2px solid currentColor; border-radius: 3px; transform: rotate(-3deg);
    text-transform: uppercase; font-size: 10px; letter-spacing: 1px; }
  .carimbo.reprovado { color: #b02a1e; } .carimbo.aprovado { color: #1e7a4c; }
  .carimbo.ressalvas { color: #9a6d14; }
  /* lupa de bancada sobre um aparelho */
  #lupa { position: absolute; width: 168px; height: 168px; border-radius: 50%;
    border: 9px solid #8b939c; outline: 3px solid #565e66; z-index: 5;
    background: rgba(240,248,255,.88); color: #17352e; pointer-events: none;
    transition: left .45s ease, top .45s ease; overflow: hidden;
    box-shadow: 0 16px 26px rgba(0,0,0,.45); }
  #lupa::after { content: ""; position: absolute; right: -58px; bottom: -34px;
    width: 92px; height: 20px; background: #6e4520; border-radius: 10px;
    transform: rotate(38deg); box-shadow: inset 0 0 0 2px #54341a; }
  #lupa .ampliado { padding: 26px 20px; font-size: 12px; }
  #lupa .alvo { display: block; margin: 8px auto; width: 110px; height: 30px;
    border: 2px dashed #c0392b; border-radius: 6px; color: #c0392b; font-weight: bold;
    text-align: center; line-height: 26px; background: #fff; }
  #lupa .regua { text-align: center; color: #445; font-size: 10.5px; }
  /* ferramentas encostadas na bancada */
  .ferramentas { display: flex; gap: 26px; align-items: center; margin: 16px 4px 0;
    color: #e6d3ab; font-size: 12px; flex-wrap: wrap; }
  .chave { display: inline-flex; align-items: center; }
  .chave .cabo { width: 64px; height: 17px; border-radius: 9px;
    background: repeating-linear-gradient(90deg,#b02a1e 0 8px,#8f2118 8px 16px); }
  .chave .haste { width: 70px; height: 6px; background: #b9c1c9; }
  .chave .ponta { width: 0; height: 0; border-top: 5px solid transparent;
    border-bottom: 5px solid transparent; border-left: 14px solid #8b939c; }
  .pinca { width: 110px; height: 8px; background: linear-gradient(180deg,#c7ced6,#8b939c);
    clip-path: polygon(0 20%, 100% 42%, 100% 58%, 0 80%); }
  /* ordem de serviço: formulário da tela */
  .ordem { margin-top: 26px; background: #f7efcf; color: #3d2f12; border-radius: 4px;
    padding: 20px 22px; box-shadow: 0 10px 22px rgba(0,0,0,.4); position: relative; }
  .ordem::before { content: "ORDEM DE SERVIÇO Nº 738"; position: absolute; top: -11px;
    left: 18px; background: #d9a441; color: #33240f; font-size: 11px; font-weight: bold;
    letter-spacing: 1.5px; padding: 3px 10px; border-radius: 2px; }
  .ordem p { margin: 6px 0 12px; font-size: 14px; }
  textarea { width: 100%; min-height: 230px; font-family: "Courier New", monospace;
    font-size: 12.5px; background: #fffdf2; border: 1px solid #c9b678; border-radius: 3px;
    padding: 10px; color: #333; }
  button { margin-top: 12px; background: #1d5c4d; color: #f4ead2; border: 0;
    padding: 11px 22px; font-size: 15px; font-weight: bold; border-radius: 4px;
    cursor: pointer; box-shadow: 0 3px 0 #123c31; }
  button:active { transform: translateY(2px); box-shadow: none; }
  #resumo { margin-top: 14px; font-size: 14px; font-weight: bold; }
  #erro { color: #b02a1e; font-weight: bold; margin-top: 10px; }
  footer { margin-top: 22px; color: #cbb489; font-size: 12.5px; }
  code { background: rgba(0,0,0,.3); padding: 1px 6px; border-radius: 3px; }
</style>
</head>
<body>
<div class="bancada">
  <header>
    <h1>ARA 738 · Testes Mobile <span class="os">bancada de assistência</span></h1>
  </header>
  <p class="slogan">Aplicativos validados em telas e sistemas reais — os aparelhos estão
  alinhados no tapete antiestático; clique num deles para levar a lupa até lá.
  Tudo roda só nesta máquina, em 127.0.0.1:7380.</p>

  <section class="tapete">
    <div class="prateleira" id="prateleira">
      <div id="lupa"><div class="ampliado" id="lupa-conteudo"></div></div>
    </div>
    <div class="ferramentas">
      <span class="chave"><span class="cabo"></span><span class="haste"></span><span class="ponta"></span></span>
      <span>chave Phillips nº 0</span>
      <span class="pinca"></span><span>pinça antiestática</span>
      <span>etiquetas de serviço amarradas em cada aparelho</span>
    </div>
  </section>

  <section class="ordem">
    <p>Descreva a tela em JSON (elementos com <code>largura_dp</code>, <code>altura_dp</code>,
    <code>fonte_sp</code>, <code>cor_texto</code>, <code>cor_fundo</code>, <code>tocavel</code>)
    e mande para a bancada: ela testa toque ≥44dp, overflow, texto que não cabe,
    contraste WCAG e fonte mínima em toda a matriz.</p>
    <textarea id="tela-json" spellcheck="false">__TELA_JSON__</textarea>
    <button id="validar" type="button">Validar na bancada</button>
    <div id="resumo"></div>
    <div id="erro"></div>
  </section>

  <footer>API local: <code>GET /api/health</code> · <code>GET /api/demo</code> ·
  <code>POST /api/validar</code> com a descrição da tela. Nenhum dado sai da máquina.</footer>
</div>
<script>
const prateleira = document.getElementById('prateleira');
const lupa = document.getElementById('lupa');
const lupaConteudo = document.getElementById('lupa-conteudo');
let aparelhos = [];

function classeVeredito(v) {
  return v === 'reprovado' ? 'reprovado' : (v === 'aprovado' ? 'aprovado' : 'ressalvas');
}
function moverLupa(indice) {
  const ap = aparelhos[indice];
  const alvo = prateleira.querySelectorAll('.aparelho')[indice];
  if (!ap || !alvo) return;
  lupa.style.left = Math.max(0, alvo.offsetLeft + alvo.offsetWidth / 2 - 84) + 'px';
  lupa.style.top = Math.max(0, alvo.offsetTop - 34) + 'px';
  const toque = ap.achados.find(a => a.regra === 'toque');
  lupaConteudo.innerHTML = '<b>' + ap.nome + '</b>' +
    (toque
      ? '<span class="alvo">' + toque.elemento + '</span>' +
        '<div class="regua">alvo abaixo de 44dp — difícil de acertar com o dedo</div>'
      : '<div class="regua" style="margin-top:22px">nenhum alvo de toque pequeno<br>neste aparelho ✓</div>');
}
function desenhar(rel) {
  aparelhos = rel.aparelhos;
  prateleira.querySelectorAll('.aparelho').forEach(el => el.remove());
  rel.aparelhos.forEach((ap, i) => {
    const largura = Math.round(78 + ap.largura_dp / 9);
    const altura = Math.round(largura * ap.altura_px / ap.largura_px * 0.82);
    const div = document.createElement('div');
    div.className = 'aparelho';
    const itens = ap.achados.slice(0, 5)
      .map(a => '<li><b>' + a.regra + '</b> · ' + a.elemento + '</li>').join('');
    div.innerHTML =
      '<div class="celular" style="width:' + largura + 'px">' +
        '<div class="tela" style="min-height:' + altura + 'px">' +
          '<div class="barra ' + classeVeredito(ap.veredito) + '">' + ap.veredito + '</div>' +
          (itens ? '<ul>' + itens + '</ul>' : '<div class="limpo">sem achados ✓</div>') +
        '</div></div>' +
      '<span class="etiqueta"><b>' + ap.nome + '</b>' + ap.so + ' · ' +
        ap.largura_px + '×' + ap.altura_px + 'px · ' + ap.largura_dp + 'dp<br>' +
        '<span class="carimbo ' + classeVeredito(ap.veredito) + '">' + ap.veredito + '</span></span>';
    div.addEventListener('click', () => moverLupa(i));
    prateleira.appendChild(div);
  });
  const r = rel.resumo;
  document.getElementById('resumo').textContent =
    'Tela “' + rel.tela + '”: ' + r.aprovados + ' aprovado(s), ' + r.com_ressalvas +
    ' com ressalvas, ' + r.reprovados + ' reprovado(s) em ' + r.dispositivos +
    ' aparelhos · ' + r.total_achados + ' achados · pior: ' + r.pior_aparelho + '.';
  moverLupa(Math.min(2, aparelhos.length - 1));
}
async function carregarDemo() {
  const resp = await fetch('/api/demo');
  desenhar(await resp.json());
}
document.getElementById('validar').addEventListener('click', async () => {
  const erro = document.getElementById('erro');
  erro.textContent = '';
  let tela;
  try { tela = JSON.parse(document.getElementById('tela-json').value); }
  catch (e) { erro.textContent = 'JSON inválido: ' + e.message; return; }
  const resp = await fetch('/api/validar', {
    method: 'POST', headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(tela)});
  const dados = await resp.json();
  if (!resp.ok) { erro.textContent = dados.erro || 'falha na validação'; return; }
  desenhar(dados);
});
carregarDemo();
</script>
</body>
</html>
"""
