import json
import sys

from .core import grafico_svg, relatorio_demo, resumo_texto, validar_tela
from .server import PORTA, servir

VERSAO = "1.0.0"
USO = f"""ARA 738 — Testes Mobile (bancada de assistência técnica)
Aplicativos validados em telas e sistemas reais. Nada sai da máquina.

Uso:
  ara738 demo                    matriz determinística de exemplo
  ara738 validar [tela.json]     valida uma tela na matriz (sem arquivo: stdin)
  ara738 validar --json arq      relatório em JSON
  ara738 grafico [arquivo]       gera o SVG aparelho × regra (ou stdout)
  ara738 serve                   bancada web em http://127.0.0.1:{PORTA}
  ara738 --version | --help
"""


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("--help", "-h", "ajuda"):
        print(USO)
        return 0
    comando, resto = args[0], args[1:]
    if comando in ("--version", "-v"):
        print("ara738", VERSAO)
    elif comando == "demo":
        print(resumo_texto(relatorio_demo()), end="")
    elif comando == "grafico":
        if resto:
            with open(resto[0], "w", encoding="utf-8") as f:
                f.write(grafico_svg())
        else:
            print(grafico_svg(), end="")
    elif comando == "serve":
        servir()
    elif comando == "validar":
        json_out = "--json" in resto
        resto = [a for a in resto if a != "--json"]
        texto = (open(resto[0], encoding="utf-8").read()
                 if resto and resto[0] != "-" else sys.stdin.read())
        try:
            rel = validar_tela(json.loads(texto))
        except (ValueError, TypeError, KeyError) as e:
            print(f"tela/JSON inválido: {e}", file=sys.stderr)
            return 1
        if json_out:
            print(json.dumps(rel, ensure_ascii=False, indent=2))
        else:
            print(resumo_texto(rel), end="")
    else:
        print("comando desconhecido:", comando, file=sys.stderr)
        print(USO)
        return 1
    return 0
