import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from testes_mobile.core import (  # noqa: E402
    DISPOSITIVOS, TELA_DEMO, grafico_svg, largura_tela_dp,
    largura_texto_estimada_dp, razao_contraste, relatorio_demo,
    resumo_texto, validar_elemento, validar_tela)
from testes_mobile.server import criar_servidor  # noqa: E402

RAIZ = os.path.join(os.path.dirname(__file__), "..")
PEQUENO = DISPOSITIVOS[0]   # 480px, densidade 1.5 -> 320dp
TABLET = DISPOSITIVOS[-1]   # 800dp


def regras(achados):
    return [a["regra"] for a in achados]


class TestContraste(unittest.TestCase):
    def test_preto_branco_e_21(self):
        self.assertAlmostEqual(razao_contraste("#000000", "#FFFFFF"), 21.0, places=1)

    def test_mesma_cor_e_1_e_simetrico(self):
        self.assertAlmostEqual(razao_contraste("#1565C0", "#1565C0"), 1.0)
        self.assertAlmostEqual(razao_contraste("#9E9E9E", "#FFFFFF"),
                               razao_contraste("#FFFFFF", "#9E9E9E"))

    def test_cinza_claro_reprova_e_azul_botao_aprova(self):
        self.assertLess(razao_contraste("#9E9E9E", "#FFFFFF"), 4.5)
        self.assertGreaterEqual(razao_contraste("#FFFFFF", "#1565C0"), 4.5)

    def test_cor_invalida(self):
        with self.assertRaises(ValueError):
            razao_contraste("azul", "#FFFFFF")


class TestRegras(unittest.TestCase):
    def test_largura_tela_dp(self):
        self.assertEqual(largura_tela_dp(PEQUENO), 320.0)
        self.assertEqual(largura_tela_dp(TABLET), 800.0)

    def test_toque_pequeno_converte_dp_para_px(self):
        el = {"nome": "Link", "tipo": "link", "largura_dp": 110, "altura_dp": 28}
        achados = validar_elemento(el, PEQUENO)
        self.assertEqual(regras(achados), ["toque"])
        self.assertIn("42px", achados[0]["detalhe"])   # 28dp × 1.5
        self.assertIn("66px", achados[0]["detalhe"])   # 44dp × 1.5
        self.assertEqual(achados[0]["severidade"], "alta")

    def test_toque_de_44dp_passa_e_nao_tocavel_ignora(self):
        botao = {"nome": "Ok", "tipo": "botao", "largura_dp": 120, "altura_dp": 44}
        self.assertEqual(validar_elemento(botao, PEQUENO), [])
        imagem = {"nome": "Ícone decorativo", "tipo": "imagem",
                  "largura_dp": 24, "altura_dp": 24}
        self.assertEqual(validar_elemento(imagem, PEQUENO), [])

    def test_overflow_so_no_aparelho_estreito(self):
        banner = {"nome": "Banner", "tipo": "imagem", "largura_dp": 400,
                  "altura_dp": 90}
        achados = validar_elemento(banner, PEQUENO)
        self.assertEqual(regras(achados), ["overflow"])
        self.assertIn("sobram 80dp (120px)", achados[0]["detalhe"])
        self.assertEqual(validar_elemento(banner, TABLET), [])

    def test_texto_que_nao_cabe(self):
        el = {"nome": "Preço", "tipo": "texto", "texto": "x" * 49,
              "largura_dp": 180, "fonte_sp": 11}
        self.assertIn("texto", regras(validar_elemento(el, TABLET)))
        self.assertAlmostEqual(largura_texto_estimada_dp("x" * 10, 10), 52.0)

    def test_fonte_minima_e_contraste_grande(self):
        pequeno = {"nome": "Nota", "tipo": "texto", "texto": "oi",
                   "largura_dp": 200, "fonte_sp": 9}
        achados = validar_elemento(pequeno, TABLET)
        self.assertEqual(regras(achados), ["fonte"])
        self.assertEqual(achados[0]["severidade"], "alta")
        # texto grande (>=18sp) usa o mínimo WCAG de 3:1
        titulo = {"nome": "Título", "tipo": "texto", "texto": "Oi",
                  "largura_dp": 200, "fonte_sp": 22,
                  "cor_texto": "#8A8A8A", "cor_fundo": "#FFFFFF"}
        self.assertNotIn("contraste", regras(validar_elemento(titulo, TABLET)))
        titulo["fonte_sp"] = 14
        self.assertIn("contraste", regras(validar_elemento(titulo, TABLET)))


class TestMatriz(unittest.TestCase):
    def test_demo_deterministica_e_contagens(self):
        rel = relatorio_demo()
        self.assertEqual(rel, relatorio_demo())
        self.assertEqual(rel["resumo"]["dispositivos"], 8)
        self.assertEqual(rel["resumo"]["reprovados"], 8)
        self.assertEqual(rel["resumo"]["total_achados"], 45)
        self.assertEqual(rel["resumo"]["por_regra"]["overflow"], 5)
        self.assertEqual(rel["resumo"]["por_regra"]["toque"], 16)
        self.assertEqual(rel["resumo"]["pior_aparelho"], PEQUENO["nome"])
        self.assertIn("Resumo da matriz", resumo_texto(rel))

    def test_tela_boa_aprova_em_tudo(self):
        tela = {"tela": "Boa", "elementos": [
            {"nome": "Botão", "tipo": "botao", "texto": "Entrar",
             "largura_dp": 280, "altura_dp": 52, "fonte_sp": 16,
             "cor_texto": "#FFFFFF", "cor_fundo": "#1565C0"}]}
        rel = validar_tela(tela)
        self.assertEqual(rel["resumo"]["aprovados"], 8)
        self.assertEqual(rel["resumo"]["total_achados"], 0)

    def test_so_ressalva_quando_sem_severidade_alta(self):
        tela = {"tela": "Quase", "elementos": [
            {"nome": "Nota", "tipo": "texto", "texto": "oi",
             "largura_dp": 200, "fonte_sp": 11,
             "cor_texto": "#1A1A1A", "cor_fundo": "#FFFFFF"}]}
        rel = validar_tela(tela)
        self.assertTrue(all(a["veredito"] == "aprovado com ressalvas"
                            for a in rel["aparelhos"]))

    def test_tela_invalida(self):
        with self.assertRaises(ValueError):
            validar_tela({"sem": "elementos"})

    def test_exemplo_igual_a_demo(self):
        with open(os.path.join(RAIZ, "exemplo", "tela.json"), encoding="utf-8") as f:
            self.assertEqual(json.load(f), TELA_DEMO)

    def test_grafico_deterministico(self):
        svg = grafico_svg()
        self.assertEqual(svg, grafico_svg())
        self.assertIn("ARA 738", svg)
        self.assertIn("Toque ≥44dp", svg)
        for disp in DISPOSITIVOS:
            self.assertIn(disp["nome"], svg)


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.fio = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.fio.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(
                f"http://127.0.0.1:{self.porta}{caminho}", timeout=5) as r:
            return r.status, r.read().decode()

    def test_health(self):
        status, corpo = self._get("/api/health")
        dados = json.loads(corpo)
        self.assertEqual(status, 200)
        self.assertEqual(dados, {"ok": True, "agente": "ara738",
                                 "versao": "1.0.0", "porta": 7380})

    def test_demo_e_pagina(self):
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["resumo"]["total_achados"], 45)
        _, pagina = self._get("/")
        self.assertIn("bancada de assistência", pagina)
        self.assertIn("TAPETE ANTIESTÁTICO", pagina)
        self.assertIn("lupa", pagina)
        self.assertNotIn("http://cdn", pagina)
        self.assertNotIn("https://", pagina)

    def test_post_validar(self):
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/validar",
            data=json.dumps(TELA_DEMO).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(pedido, timeout=5) as r:
            dados = json.loads(r.read())
        self.assertEqual(dados["resumo"]["reprovados"], 8)

    def test_post_invalido_e_404(self):
        pedido = urllib.request.Request(
            f"http://127.0.0.1:{self.porta}/api/validar",
            data=b'{"sem": "elementos"}',
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(pedido, timeout=5)
        self.assertEqual(ctx.exception.code, 400)
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self._get("/nada")
        self.assertEqual(ctx.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
