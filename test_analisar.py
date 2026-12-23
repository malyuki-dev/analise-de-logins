"""Execute com python -m unittest -v na pasta do projeto."""

import unittest
from datetime import datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory

from analisar import ARQUIVO, detectar, ler_eventos

FALHA, SUCESSO = "login_failed", "login_success"


def evento(segundos, tipo, conta="demo", ip="192.0.2.10"):
    instante = datetime(2026, 12, 1, 23, 58) + timedelta(seconds=segundos)
    return instante, conta, ip, tipo


class Testes(unittest.TestCase):
    def test_exemplo_completo(self):
        dados = ler_eventos(ARQUIVO)
        self.assertEqual(len(dados), 10)
        self.assertEqual(detectar(dados), [
            ("demo", "192.0.2.10", (dados[0][0], dados[2][0]), dados[4][0])
        ])

    def test_cinco_minutos_exatos_e_virada_do_dia(self):
        dados = [evento(0, FALHA), evento(60, FALHA), evento(300, SUCESSO)]
        self.assertEqual(len(detectar(dados)), 1)

    def test_um_segundo_fora_da_janela(self):
        dados = [evento(0, FALHA), evento(60, FALHA), evento(301, SUCESSO)]
        self.assertEqual(detectar(dados), [])

    def test_nao_mistura_contas(self):
        dados = [evento(0, FALHA), evento(5, FALHA, "bia"), evento(9, SUCESSO)]
        self.assertEqual(detectar(dados), [])

    def test_nao_mistura_ips(self):
        dados = [evento(0, FALHA), evento(5, FALHA),
                 evento(9, SUCESSO, ip="192.0.2.11")]
        self.assertEqual(detectar(dados), [])

    def test_sucesso_reinicia_contagem(self):
        dados = [evento(0, FALHA), evento(1, FALHA), evento(2, SUCESSO),
                 evento(3, FALHA), evento(4, SUCESSO)]
        self.assertEqual(len(detectar(dados)), 1)

    def test_sem_sucesso_nao_ha_alerta(self):
        self.assertEqual(detectar([evento(0, FALHA), evento(5, FALHA)]), [])

    def test_entrada_fora_de_ordem(self):
        with TemporaryDirectory() as pasta:
            linhas = ARQUIVO.read_text(encoding="utf-8").splitlines()
            arquivo = Path(pasta) / "invertido.csv"
            arquivo.write_text("\n".join([linhas[0]] + linhas[:0:-1]), encoding="utf-8")
            self.assertEqual(ler_eventos(arquivo), ler_eventos(ARQUIVO))

    def test_erro_indica_linha(self):
        with TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "invalido.csv"
            arquivo.write_text("horario_utc,conta,ip,evento\nlinha incompleta\n",
                               encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Linha 2"):
                ler_eventos(arquivo)


if __name__ == "__main__":
    unittest.main()
