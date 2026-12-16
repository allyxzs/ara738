"""Núcleo do ARA 738 — Testes Mobile.

Valida a descrição JSON de uma tela contra uma matriz de dispositivos:
alvos de toque, overflow horizontal, texto que não cabe, contraste WCAG
e fonte mínima legível. Só biblioteca padrão, tudo local e determinístico.
"""
DATA_REFERENCIA = "2026-12-16"
TOQUE_MINIMO_DP = 44.0
FONTE_MINIMA_SP = 12.0
CONTRASTE_NORMAL = 4.5
CONTRASTE_GRANDE = 3.0
TIPOS_TOCAVEIS = {"botao", "link", "checkbox", "radio", "interruptor", "campo", "icone"}

# Matriz padrão: nome, largura/altura em px físicos, densidade (px por dp), SO.
DISPOSITIVOS = [
    {"nome": "Android básico 5,0\"", "largura_px": 480, "altura_px": 854,
     "densidade": 1.5, "so": "Android 12"},
    {"nome": "Compacto Android 6,5\"", "largura_px": 720, "altura_px": 1600,
     "densidade": 2.0, "so": "Android 13"},
    {"nome": "iPhone SE (2ª ger.)", "largura_px": 750, "altura_px": 1334,
     "densidade": 2.0, "so": "iOS 17"},
    {"nome": "Galaxy S23", "largura_px": 1080, "altura_px": 2340,
     "densidade": 3.0, "so": "Android 14"},
    {"nome": "iPhone 15 Pro", "largura_px": 1179, "altura_px": 2556,
     "densidade": 3.0, "so": "iOS 17"},
    {"nome": "Pixel 8", "largura_px": 1080, "altura_px": 2400,
     "densidade": 2.625, "so": "Android 14"},
    {"nome": "Dobrável aberto", "largura_px": 1812, "altura_px": 2176,
     "densidade": 2.625, "so": "Android 14"},
    {"nome": "Tablet 10,9\"", "largura_px": 1600, "altura_px": 2560,
     "densidade": 2.0, "so": "Android 13"},
]

TELA_DEMO = {
    "tela": "Checkout — pagamento",
    "elementos": [
        {"nome": "Título", "tipo": "texto", "texto": "Finalizar compra",
         "largura_dp": 300, "altura_dp": 32, "fonte_sp": 22,
         "cor_texto": "#1A1A1A", "cor_fundo": "#FFFFFF"},
        {"nome": "Botão Pagar agora", "tipo": "botao", "texto": "Pagar agora",
         "largura_dp": 320, "altura_dp": 52, "fonte_sp": 16, "tocavel": True,
         "cor_texto": "#FFFFFF", "cor_fundo": "#1565C0"},
        {"nome": "Link dos termos", "tipo": "link", "texto": "Ler os termos",
         "largura_dp": 110, "altura_dp": 28, "fonte_sp": 13, "tocavel": True,
         "cor_texto": "#1565C0", "cor_fundo": "#FFFFFF"},
        {"nome": "Banner da promoção", "tipo": "imagem",
         "largura_dp": 400, "altura_dp": 90},
        {"nome": "Preço parcelado", "tipo": "texto",
         "texto": "R$ 1.299,90 em 12x sem juros no cartão de crédito",
         "largura_dp": 180, "altura_dp": 18, "fonte_sp": 11,
         "cor_texto": "#9E9E9E", "cor_fundo": "#FFFFFF"},
        {"nome": "Caixa do cupom", "tipo": "campo", "texto": "Cupom de desconto",
         "largura_dp": 260, "altura_dp": 40, "fonte_sp": 14, "tocavel": True,
         "cor_texto": "#333333", "cor_fundo": "#F5F5F5"},
        {"nome": "Aviso de frete", "tipo": "texto",
         "texto": "Frete grátis acima de R$ 199",
         "largura_dp": 280, "altura_dp": 20, "fonte_sp": 14,
         "cor_texto": "#2E7D32", "cor_fundo": "#FFFFFF"},
    ],
}


def largura_tela_dp(dispositivo):
    return dispositivo["largura_px"] / dispositivo["densidade"]


def _canal_luminancia(valor):
    c = valor / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminancia_relativa(cor_hex):
    texto = str(cor_hex).strip().lstrip("#")
    if len(texto) == 3:
        texto = "".join(c * 2 for c in texto)
    if len(texto) != 6:
        raise ValueError(f"cor inválida: {cor_hex!r}")
    r, g, b = (int(texto[i:i + 2], 16) for i in (0, 2, 4))
    return (0.2126 * _canal_luminancia(r) + 0.7152 * _canal_luminancia(g)
            + 0.0722 * _canal_luminancia(b))


def razao_contraste(cor_a, cor_b):
    la, lb = luminancia_relativa(cor_a), luminancia_relativa(cor_b)
    maior, menor = max(la, lb), min(la, lb)
    return (maior + 0.05) / (menor + 0.05)


def largura_texto_estimada_dp(texto, fonte_sp):
    """Estimativa média: glifo médio ≈ 0,52 × tamanho da fonte."""
    return len(str(texto)) * float(fonte_sp) * 0.52


def _achado(regra, severidade, elemento, detalhe):
    return {"regra": regra, "severidade": severidade,
            "elemento": elemento, "detalhe": detalhe}


def validar_elemento(elemento, dispositivo):
    """Aplica todas as regras a um elemento num dispositivo."""
    achados = []
    nome = str(elemento.get("nome", "(sem nome)"))
    tipo = str(elemento.get("tipo", "texto")).lower()
    densidade = float(dispositivo["densidade"])
    tela_dp = largura_tela_dp(dispositivo)
    largura = elemento.get("largura_dp")
    altura = elemento.get("altura_dp")
    fonte = elemento.get("fonte_sp")
    tocavel = bool(elemento.get("tocavel", tipo in TIPOS_TOCAVEIS))

    if tocavel:
        for rotulo, medida in (("altura", altura), ("largura", largura)):
            if medida is not None and float(medida) < TOQUE_MINIMO_DP:
                achados.append(_achado(
                    "toque", "alta", nome,
                    f"{rotulo} de {float(medida):g}dp "
                    f"({float(medida) * densidade:.0f}px neste aparelho) abaixo do "
                    f"mínimo de {TOQUE_MINIMO_DP:g}dp "
                    f"({TOQUE_MINIMO_DP * densidade:.0f}px)"))
    if largura is not None and float(largura) > tela_dp:
        excesso = float(largura) - tela_dp
        achados.append(_achado(
            "overflow", "alta", nome,
            f"{float(largura):g}dp de largura numa tela de {tela_dp:.0f}dp "
            f"({dispositivo['largura_px']}px ÷ {densidade:g}): "
            f"sobram {excesso:.0f}dp ({excesso * densidade:.0f}px) fora da tela"))
    if elemento.get("texto") and fonte:
        precisa = largura_texto_estimada_dp(elemento["texto"], fonte)
        disponivel = float(largura) if largura is not None else tela_dp
        if precisa > disponivel:
            achados.append(_achado(
                "texto", "media", nome,
                f"texto de {len(str(elemento['texto']))} caracteres a "
                f"{float(fonte):g}sp precisa de ≈{precisa:.0f}dp, mas cabem "
                f"{disponivel:.0f}dp: vai truncar ou quebrar feio"))
    if elemento.get("cor_texto") and elemento.get("cor_fundo"):
        razao = razao_contraste(elemento["cor_texto"], elemento["cor_fundo"])
        minimo = CONTRASTE_GRANDE if fonte and float(fonte) >= 18 else CONTRASTE_NORMAL
        if razao < minimo:
            achados.append(_achado(
                "contraste", "alta" if razao < CONTRASTE_GRANDE else "media", nome,
                f"contraste {razao:.2f}:1 entre {elemento['cor_texto']} e "
                f"{elemento['cor_fundo']}, abaixo do mínimo WCAG de {minimo:g}:1"))
    if fonte is not None and float(fonte) < FONTE_MINIMA_SP:
        achados.append(_achado(
            "fonte", "alta" if float(fonte) < 10 else "media", nome,
            f"fonte de {float(fonte):g}sp abaixo do mínimo legível de "
            f"{FONTE_MINIMA_SP:g}sp"))
    return achados


def validar_tela(tela, dispositivos=None):
    """Valida a tela em toda a matriz e devolve o relatório completo."""
    if not isinstance(tela, dict) or not isinstance(tela.get("elementos"), list):
        raise ValueError("a tela precisa ser um objeto JSON com a lista 'elementos'")
    matriz = dispositivos if dispositivos is not None else DISPOSITIVOS
    aparelhos = []
    for disp in matriz:
        achados = []
        for elemento in tela["elementos"]:
            achados.extend(validar_elemento(elemento, disp))
        altas = sum(1 for a in achados if a["severidade"] == "alta")
        if altas:
            veredito = "reprovado"
        elif achados:
            veredito = "aprovado com ressalvas"
        else:
            veredito = "aprovado"
        aparelhos.append({
            "nome": disp["nome"], "so": disp["so"],
            "largura_px": disp["largura_px"], "altura_px": disp["altura_px"],
            "densidade": disp["densidade"],
            "largura_dp": round(largura_tela_dp(disp), 1),
            "achados": achados, "total_achados": len(achados),
            "achados_altos": altas, "veredito": veredito,
        })
    por_regra, por_severidade = {}, {}
    for ap in aparelhos:
        for a in ap["achados"]:
            por_regra[a["regra"]] = por_regra.get(a["regra"], 0) + 1
            por_severidade[a["severidade"]] = por_severidade.get(a["severidade"], 0) + 1
    pior = max(aparelhos, key=lambda a: (a["achados_altos"], a["total_achados"]),
               default=None)
    return {
        "tela": str(tela.get("tela", "Tela sem nome")),
        "data_referencia": DATA_REFERENCIA,
        "elementos": len(tela["elementos"]),
        "aparelhos": aparelhos,
        "resumo": {
            "dispositivos": len(aparelhos),
            "aprovados": sum(1 for a in aparelhos if a["veredito"] == "aprovado"),
            "com_ressalvas": sum(1 for a in aparelhos
                                 if a["veredito"] == "aprovado com ressalvas"),
            "reprovados": sum(1 for a in aparelhos if a["veredito"] == "reprovado"),
            "total_achados": sum(a["total_achados"] for a in aparelhos),
            "por_regra": dict(sorted(por_regra.items())),
            "por_severidade": dict(sorted(por_severidade.items())),
            "pior_aparelho": pior["nome"] if pior else None,
        },
    }


def relatorio_demo():
    return validar_tela(TELA_DEMO)


_ICONES = {"aprovado": "OK ", "aprovado com ressalvas": "OBS", "reprovado": "NÃO"}


def resumo_texto(rel):
    linhas = [
        f"ARA 738 · Testes Mobile — tela “{rel['tela']}” "
        f"({rel['elementos']} elementos, referência {rel['data_referencia']})",
        "Aplicativos validados em telas e sistemas reais, sem sair da máquina.",
        "",
    ]
    for ap in rel["aparelhos"]:
        linhas.append(
            f"[{_ICONES[ap['veredito']]}] {ap['nome']} · {ap['so']} · "
            f"{ap['largura_px']}×{ap['altura_px']}px · densidade {ap['densidade']:g} "
            f"· tela de {ap['largura_dp']:g}dp — {ap['veredito']} "
            f"({ap['total_achados']} achado(s), {ap['achados_altos']} de severidade alta)")
        for a in ap["achados"]:
            linhas.append(f"    - [{a['regra']}/{a['severidade']}] "
                          f"{a['elemento']}: {a['detalhe']}")
    r = rel["resumo"]
    linhas += [
        "",
        f"Resumo da matriz: {r['dispositivos']} aparelhos · {r['aprovados']} aprovado(s) · "
        f"{r['com_ressalvas']} com ressalvas · {r['reprovados']} reprovado(s) · "
        f"{r['total_achados']} achados no total.",
        "Achados por regra: " + (", ".join(f"{k} {v}" for k, v in r["por_regra"].items())
                                 or "nenhum"),
        f"Pior aparelho: {r['pior_aparelho']}.",
    ]
    return "\n".join(linhas) + "\n"


_REGRAS = [("toque", "Toque ≥44dp"), ("overflow", "Overflow"),
           ("texto", "Texto cabe"), ("contraste", "Contraste"),
           ("fonte", "Fonte ≥12sp")]


def grafico_svg(rel=None):
    """Grade aparelho × regra da demo, determinística byte a byte."""
    rel = rel if rel is not None else relatorio_demo()
    aparelhos = rel["aparelhos"]
    larg, alt = 960, 150 + 44 * len(aparelhos)
    x0, largura_nome, celula = 300, 292, 118
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{larg}" height="{alt}" '
        f'viewBox="0 0 {larg} {alt}" font-family="Verdana, sans-serif">',
        f'<rect width="{larg}" height="{alt}" fill="#17352e"/>',
        '<text x="36" y="48" font-size="26" font-weight="bold" fill="#f4ead2">'
        'ARA 738 · Testes Mobile</text>',
        f'<text x="36" y="76" font-size="15" fill="#b9d6c9">Matriz de dispositivos × '
        f'regras — tela “{rel["tela"]}” ({rel["data_referencia"]})</text>',
    ]
    for j, (_, rotulo) in enumerate(_REGRAS):
        partes.append(f'<text x="{x0 + j * celula + celula // 2}" y="112" '
                      f'font-size="13" font-weight="bold" fill="#f4ead2" '
                      f'text-anchor="middle">{rotulo}</text>')
    for i, ap in enumerate(aparelhos):
        y = 126 + i * 44
        partes.append(f'<rect x="28" y="{y}" width="{larg - 56}" height="38" rx="6" '
                      f'fill="{"#1e463c" if i % 2 == 0 else "#1a3f36"}"/>')
        partes.append(f'<text x="40" y="{y + 24}" font-size="14" fill="#f4ead2">'
                      f'{ap["nome"]} · {ap["largura_dp"]:g}dp</text>')
        for j, (regra, _) in enumerate(_REGRAS):
            n = sum(1 for a in ap["achados"] if a["regra"] == regra)
            alta = any(a["regra"] == regra and a["severidade"] == "alta"
                       for a in ap["achados"])
            cor = "#c0392b" if alta else ("#d9a441" if n else "#2e9e6b")
            simbolo = "✗" if alta else ("!" if n else "✓")
            cx = x0 + j * celula + celula // 2
            partes.append(f'<circle cx="{cx}" cy="{y + 19}" r="13" fill="{cor}"/>')
            partes.append(f'<text x="{cx}" y="{y + 24}" font-size="13" '
                          f'font-weight="bold" fill="#ffffff" '
                          f'text-anchor="middle">{simbolo}{n or ""}</text>')
    r = rel["resumo"]
    partes.append(f'<text x="36" y="{alt - 18}" font-size="14" fill="#b9d6c9">'
                  f'{r["reprovados"]} de {r["dispositivos"]} aparelhos reprovados · '
                  f'{r["total_achados"]} achados · pior: {r["pior_aparelho"]}</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
