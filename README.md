# ARA 738 · Testes Mobile

![Demonstração da bancada: a lupa varre os aparelhos e os achados acendem](assets/demo.gif)

![Logo do ARA 738: celular sob a lupa da bancada](assets/logo.svg)

**Aplicativos validados em telas e sistemas reais.**

O ARA 738 é uma bancada de assistência técnica local: você descreve uma tela
do seu aplicativo em JSON e ele alinha a tela numa matriz de 8 dispositivos —
do Android básico de 320dp ao tablet de 800dp, passando por iPhone SE, Galaxy
S23, iPhone 15 Pro, Pixel 8 e um dobrável aberto — e confere, aparelho por
aparelho, se a tela sobrevive em cada um. Nada sai da sua máquina: só
biblioteca padrão do Python, servidor apenas em `127.0.0.1:7380`, sem CDN,
sem telemetria, sem dependências.

## O que ele confere

Para cada elemento da tela, em cada dispositivo da matriz (nome, largura e
altura em px físicos, densidade e SO/versão):

- **Alvo de toque** — elementos tocáveis (botão, link, campo, checkbox…)
  precisam de pelo menos **44dp** de altura e largura. O relatório converte
  dp→px pela densidade de cada aparelho: um link de 28dp são 42px no Android
  básico (densidade 1.5) e 84px num aparelho de densidade 3 — mas o mínimo
  também sobe, de 66px para 132px, e o dedo continua errando.
- **Overflow horizontal** — elemento mais largo que a tela
  (`largura_px ÷ densidade` = largura em dp), com o excesso em dp e px.
  Um banner de 400dp estoura em 5 dos 8 aparelhos da matriz.
- **Texto que não cabe** — estimativa da largura do texto
  (caracteres × fonte × 0,52) contra o espaço do elemento: o que vai truncar
  ou quebrar feio é apontado antes de ir para a loja.
- **Contraste texto/fundo** — razão de contraste WCAG calculada da
  luminância relativa das cores: mínimo de 4.5:1 para texto normal e 3:1
  para texto grande (≥18sp).
- **Fonte mínima legível** — abaixo de 12sp vira achado (abaixo de 10sp,
  severidade alta).

Cada aparelho recebe um **veredito** — aprovado, aprovado com ressalvas
(só achados de severidade média) ou reprovado (qualquer achado alto) — e o
relatório fecha com o resumo da matriz: contagens, achados por regra e o
pior aparelho.

## Exemplo conferido (saída real da demo)

A demo é determinística e offline: uma tela de checkout fictícia com um link
de 28dp, um banner de 400dp, preço em cinza claro a 11sp e uma caixa de
cupom de 40dp, referência fixa de 2026-12-16.

```text
ARA 738 · Testes Mobile — tela “Checkout — pagamento” (7 elementos, referência 2026-12-16)
Aplicativos validados em telas e sistemas reais, sem sair da máquina.

[NÃO] Android básico 5,0" · Android 12 · 480×854px · densidade 1.5 · tela de 320dp — reprovado (6 achado(s), 4 de severidade alta)
    - [toque/alta] Link dos termos: altura de 28dp (42px neste aparelho) abaixo do mínimo de 44dp (66px)
    - [overflow/alta] Banner da promoção: 400dp de largura numa tela de 320dp (480px ÷ 1.5): sobram 80dp (120px) fora da tela
    - [texto/media] Preço parcelado: texto de 49 caracteres a 11sp precisa de ≈280dp, mas cabem 180dp: vai truncar ou quebrar feio
    - [contraste/alta] Preço parcelado: contraste 2.68:1 entre #9E9E9E e #FFFFFF, abaixo do mínimo WCAG de 4.5:1
    - [fonte/media] Preço parcelado: fonte de 11sp abaixo do mínimo legível de 12sp
    - [toque/alta] Caixa do cupom: altura de 40dp (60px neste aparelho) abaixo do mínimo de 44dp (66px)
[NÃO] Compacto Android 6,5" · Android 13 · 720×1600px · densidade 2 · tela de 360dp — reprovado (6 achado(s), 4 de severidade alta)
    - [toque/alta] Link dos termos: altura de 28dp (56px neste aparelho) abaixo do mínimo de 44dp (88px)
    - [overflow/alta] Banner da promoção: 400dp de largura numa tela de 360dp (720px ÷ 2): sobram 40dp (80px) fora da tela
    - [texto/media] Preço parcelado: texto de 49 caracteres a 11sp precisa de ≈280dp, mas cabem 180dp: vai truncar ou quebrar feio
    - [contraste/alta] Preço parcelado: contraste 2.68:1 entre #9E9E9E e #FFFFFF, abaixo do mínimo WCAG de 4.5:1
    - [fonte/media] Preço parcelado: fonte de 11sp abaixo do mínimo legível de 12sp
    - [toque/alta] Caixa do cupom: altura de 40dp (80px neste aparelho) abaixo do mínimo de 44dp (88px)
[NÃO] iPhone SE (2ª ger.) · iOS 17 · 750×1334px · densidade 2 · tela de 375dp — reprovado (6 achado(s), 4 de severidade alta)
    - [toque/alta] Link dos termos: altura de 28dp (56px neste aparelho) abaixo do mínimo de 44dp (88px)
    - [overflow/alta] Banner da promoção: 400dp de largura numa tela de 375dp (750px ÷ 2): sobram 25dp (50px) fora da tela
    - [texto/media] Preço parcelado: texto de 49 caracteres a 11sp precisa de ≈280dp, mas cabem 180dp: vai truncar ou quebrar feio
    - [contraste/alta] Preço parcelado: contraste 2.68:1 entre #9E9E9E e #FFFFFF, abaixo do mínimo WCAG de 4.5:1
    - [fonte/media] Preço parcelado: fonte de 11sp abaixo do mínimo legível de 12sp
    - [toque/alta] Caixa do cupom: altura de 40dp (80px neste aparelho) abaixo do mínimo de 44dp (88px)
[NÃO] Galaxy S23 · Android 14 · 1080×2340px · densidade 3 · tela de 360dp — reprovado (6 achado(s), 4 de severidade alta)
    - [toque/alta] Link dos termos: altura de 28dp (84px neste aparelho) abaixo do mínimo de 44dp (132px)
    - [overflow/alta] Banner da promoção: 400dp de largura numa tela de 360dp (1080px ÷ 3): sobram 40dp (120px) fora da tela
    - [texto/media] Preço parcelado: texto de 49 caracteres a 11sp precisa de ≈280dp, mas cabem 180dp: vai truncar ou quebrar feio
    - [contraste/alta] Preço parcelado: contraste 2.68:1 entre #9E9E9E e #FFFFFF, abaixo do mínimo WCAG de 4.5:1
    - [fonte/media] Preço parcelado: fonte de 11sp abaixo do mínimo legível de 12sp
    - [toque/alta] Caixa do cupom: altura de 40dp (120px neste aparelho) abaixo do mínimo de 44dp (132px)
[NÃO] iPhone 15 Pro · iOS 17 · 1179×2556px · densidade 3 · tela de 393dp — reprovado (6 achado(s), 4 de severidade alta)
    - [toque/alta] Link dos termos: altura de 28dp (84px neste aparelho) abaixo do mínimo de 44dp (132px)
    - [overflow/alta] Banner da promoção: 400dp de largura numa tela de 393dp (1179px ÷ 3): sobram 7dp (21px) fora da tela
    - [texto/media] Preço parcelado: texto de 49 caracteres a 11sp precisa de ≈280dp, mas cabem 180dp: vai truncar ou quebrar feio
    - [contraste/alta] Preço parcelado: contraste 2.68:1 entre #9E9E9E e #FFFFFF, abaixo do mínimo WCAG de 4.5:1
    - [fonte/media] Preço parcelado: fonte de 11sp abaixo do mínimo legível de 12sp
    - [toque/alta] Caixa do cupom: altura de 40dp (120px neste aparelho) abaixo do mínimo de 44dp (132px)
[NÃO] Pixel 8 · Android 14 · 1080×2400px · densidade 2.625 · tela de 411.4dp — reprovado (5 achado(s), 3 de severidade alta)
    - [toque/alta] Link dos termos: altura de 28dp (74px neste aparelho) abaixo do mínimo de 44dp (116px)
    - [texto/media] Preço parcelado: texto de 49 caracteres a 11sp precisa de ≈280dp, mas cabem 180dp: vai truncar ou quebrar feio
    - [contraste/alta] Preço parcelado: contraste 2.68:1 entre #9E9E9E e #FFFFFF, abaixo do mínimo WCAG de 4.5:1
    - [fonte/media] Preço parcelado: fonte de 11sp abaixo do mínimo legível de 12sp
    - [toque/alta] Caixa do cupom: altura de 40dp (105px neste aparelho) abaixo do mínimo de 44dp (116px)
[NÃO] Dobrável aberto · Android 14 · 1812×2176px · densidade 2.625 · tela de 690.3dp — reprovado (5 achado(s), 3 de severidade alta)
    - [toque/alta] Link dos termos: altura de 28dp (74px neste aparelho) abaixo do mínimo de 44dp (116px)
    - [texto/media] Preço parcelado: texto de 49 caracteres a 11sp precisa de ≈280dp, mas cabem 180dp: vai truncar ou quebrar feio
    - [contraste/alta] Preço parcelado: contraste 2.68:1 entre #9E9E9E e #FFFFFF, abaixo do mínimo WCAG de 4.5:1
    - [fonte/media] Preço parcelado: fonte de 11sp abaixo do mínimo legível de 12sp
    - [toque/alta] Caixa do cupom: altura de 40dp (105px neste aparelho) abaixo do mínimo de 44dp (116px)
[NÃO] Tablet 10,9" · Android 13 · 1600×2560px · densidade 2 · tela de 800dp — reprovado (5 achado(s), 3 de severidade alta)
    - [toque/alta] Link dos termos: altura de 28dp (56px neste aparelho) abaixo do mínimo de 44dp (88px)
    - [texto/media] Preço parcelado: texto de 49 caracteres a 11sp precisa de ≈280dp, mas cabem 180dp: vai truncar ou quebrar feio
    - [contraste/alta] Preço parcelado: contraste 2.68:1 entre #9E9E9E e #FFFFFF, abaixo do mínimo WCAG de 4.5:1
    - [fonte/media] Preço parcelado: fonte de 11sp abaixo do mínimo legível de 12sp
    - [toque/alta] Caixa do cupom: altura de 40dp (80px neste aparelho) abaixo do mínimo de 44dp (88px)

Resumo da matriz: 8 aparelhos · 0 aprovado(s) · 0 com ressalvas · 8 reprovado(s) · 45 achados no total.
Achados por regra: contraste 8, fonte 8, overflow 5, texto 8, toque 16
Pior aparelho: Android básico 5,0".
```

## A bancada

![Print da bancada: celulares alinhados no tapete antiestático, lupa sobre o iPhone SE](assets/print.png)

A interface é a bancada da assistência: tampo de madeira, tapete
antiestático verde com grade milimétrica, os aparelhos de tamanhos
diferentes alinhados com as telas acesas mostrando os achados, etiquetas de
serviço amarradas com o veredito carimbado, chave Phillips e pinça
encostadas — e a lupa de bancada, que você move clicando num aparelho para
ampliar o alvo de toque pequeno dele. A descrição da tela vai numa ordem de
serviço: edite o JSON e mande validar de novo.

![Grade aparelho × regra gerada pelo próprio código](assets/grafico.svg)

O gráfico acima é gerado pelo próprio código (`ara738 grafico`), de forma
determinística byte a byte: cada célula diz se a regra passou (✓), tem
ressalva (!) ou reprovou (✗) naquele aparelho.

## Como rodar

Requer Python 3.10+ (só biblioteca padrão).

```sh
./bin/ara738 demo                          # matriz de exemplo, determinística
./bin/ara738 validar exemplo/tela.json     # valida a sua tela na matriz
./bin/ara738 validar --json exemplo/tela.json
./bin/ara738 grafico assets/grafico.svg    # grade aparelho × regra em SVG
./bin/ara738 serve                         # bancada em http://127.0.0.1:7380
./bin/ara738 --version
./bin/ara738 --help
```

Ou pelos atalhos do `Makefile`: `make demo`, `make serve`, `make test`,
`make grafico`, `make assets`, `make check`.

### Formato da tela (JSON)

```json
{
  "tela": "Checkout — pagamento",
  "elementos": [
    {"nome": "Botão Pagar agora", "tipo": "botao", "texto": "Pagar agora",
     "largura_dp": 320, "altura_dp": 52, "fonte_sp": 16, "tocavel": true,
     "cor_texto": "#FFFFFF", "cor_fundo": "#1565C0"},
    {"nome": "Link dos termos", "tipo": "link", "texto": "Ler os termos",
     "largura_dp": 110, "altura_dp": 28, "fonte_sp": 13, "tocavel": true,
     "cor_texto": "#1565C0", "cor_fundo": "#FFFFFF"}
  ]
}
```

Tipos tocáveis por padrão: `botao`, `link`, `checkbox`, `radio`,
`interruptor`, `campo` e `icone` (dá para forçar com `"tocavel": true/false`).
Veja `exemplo/tela.json` para a tela completa da demo.

## API local

Com `./bin/ara738 serve` no ar (só `127.0.0.1:7380`):

| Rota | O que faz |
| --- | --- |
| `GET /` | a bancada de assistência |
| `GET /api/health` | `{"ok": true, "agente": "ara738", "versao": "1.0.0", "porta": 7380}` |
| `GET /api/demo` | relatório completo da tela de exemplo em JSON |
| `POST /api/validar` | corpo = descrição da tela em JSON; devolve o relatório da matriz |

## Testes

```sh
make test    # unittest: núcleo, demo/gráfico determinísticos e servidor
make check   # testes + gráfico com diff byte a byte + demo + exemplo
```

São 20 testes cobrindo contraste WCAG (preto/branco = 21:1), conversão
dp→px por densidade, overflow só no aparelho estreito, texto que não cabe,
fonte mínima, vereditos da matriz, determinismo da demo e do gráfico e o
servidor (health, demo, POST válido/inválido, página e 404).

## Privacidade

Tudo roda localmente: a descrição da sua tela nunca sai da máquina, o
servidor escuta só em `127.0.0.1`, a página não carrega CDN nem fonte
externa e não há telemetria. A matriz de dispositivos é uma referência de
tamanhos e densidades comuns — ela ajuda a pegar os problemas clássicos de
layout antes do teste em aparelho físico, mas não substitui testar no
dispositivo real.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
