import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app import EXEMPLO, app


class PassosDemoTest(unittest.TestCase):
    def setUp(self):
        flags = patch.dict("os.environ", {"MODO_DEMO": "1", "MODO_PILOTO": "0"})
        flags.start()
        self.addCleanup(flags.stop)
        self.client = TestClient(app)
        self.addCleanup(self.client.close)

    def passos(self, texto):
        resposta = self.client.post("/v1/dividir-tarefa", json={"texto": texto})
        self.assertEqual(resposta.status_code, 200)
        return resposta.json()

    def test_mantem_prazo_excecao_e_regra_para_atrasos(self):
        texto = (
            "Para participar da oficina fictícia, encaminhe o formulário assinado e um comprovante "
            "de vínculo até 18 de dezembro, às 17h. "
            "Caso já tenha apresentado o comprovante neste semestre, envie somente o formulário assinado. "
            "As inscrições enviadas após o prazo serão analisadas apenas se houver vagas."
        )
        resultado = self.passos(texto)
        esperado = texto.replace("encaminhe", "envie")
        self.assertEqual(resultado["passos"], [esperado])
        self.assertEqual(resultado["primeiro_passo"], esperado)
        self.assertEqual(resultado["informacoes_faltantes"], [])

    def test_condicao_isolada_permanece_na_instrucao(self):
        texto = "Se o formulário estiver incompleto, não envie o documento."
        self.assertEqual(self.passos(texto)["passos"], [texto])

    def test_acoes_em_lista_e_texto_sem_acao(self):
        resultado = self.passos("1. Abra o formulário.\n2. Preencha seus dados.")
        self.assertEqual(resultado["passos"], ["Abra o formulário.", "Preencha seus dados."])
        resultado = self.passos("O formulário está disponível no portal.")
        self.assertEqual(resultado["passos"], [])
        self.assertIsNone(resultado["primeiro_passo"])

    def test_prazo_em_frase_separada_fica_junto_da_acao(self):
        texto = "Envie o formulário. O prazo termina às 17h. Guarde uma cópia."
        self.assertEqual(self.passos(texto)["passos"], [
            "Envie o formulário. O prazo termina às 17h.",
            "Guarde uma cópia.",
        ])

    def test_preserva_exemplo_preparado(self):
        self.assertEqual(self.passos(EXEMPLO)["primeiro_passo"], "Separe o comprovante.")


if __name__ == "__main__":
    unittest.main()
