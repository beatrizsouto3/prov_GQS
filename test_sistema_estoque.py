import unittest
# Importando as funções que serão desenvolvidas no arquivo principal
from sistema_estoque import (
    repor_estoque,
    calcular_percentual_vendas,
    calcular_arrecadacao_mensal,
    calcular_variacao_faturamento
)

class TestSistemaEstoque(unittest.TestCase):

    # --- Testes: Reposição de Estoque ---
    def test_repor_estoque_varios_abaixo_limite(self):
        produtos = [("Arroz", 10), ("Feijão", 3), ("Macarrão", 2), ("Óleo", 5)]
        # Espera-se 2 (Feijão e Macarrão estão abaixo de 5)
        self.assertEqual(repor_estoque(produtos), 2)

    def test_repor_estoque_nenhum_abaixo_limite(self):
        produtos = [("Arroz", 10), ("Óleo", 5), ("Açúcar", 20)]
        self.assertEqual(repor_estoque(produtos), 0)

    def test_repor_estoque_lista_vazia(self):
        self.assertEqual(repor_estoque([]), 0)

    # --- Testes: Percentual de Vendas por Produto ---
    def test_percentual_vendas_unica_venda(self):
        vendas = [(1, "P1", 10)]
        resultado = calcular_percentual_vendas(vendas)
        self.assertEqual(resultado, [("P1", 100.0)])

    def test_percentual_vendas_multiplas(self):
        vendas = [
            (1, "P1", 10),
            (2, "P2", 30),
            (3, "P1", 10)
        ]
        # Total 50. P1: 20 (40%), P2: 30 (60%)
        resultado = calcular_percentual_vendas(vendas)
        self.assertIn(("P1", 40.0), resultado)
        self.assertIn(("P2", 60.0), resultado)

    def test_percentual_vendas_zeradas(self):
        # Caso a lista de vendas esteja vazia
        self.assertEqual(calcular_percentual_vendas([]), [])

    # --- Testes: Arrecadação Mensal ---
    def test_arrecadacao_valores_decimais(self):
        vendas = [(1, 150.50), (2, 200.25), (3, 50.25)]
        self.assertEqual(calcular_arrecadacao_mensal(vendas), 401.0)

    def test_arrecadacao_lista_vazia(self):
        self.assertEqual(calcular_arrecadacao_mensal([]), 0.0)

    def test_arrecadacao_valores_zerados(self):
        vendas = [(1, 0.0), (2, 0.0)]
        self.assertEqual(calcular_arrecadacao_mensal(vendas), 0.0)

    # --- Testes: Variação Mensal de Faturamento ---
    def test_variacao_crescimento_positivo(self):
        faturamentos = [('1/22', 1000.0), ('2/22', 1500.0)]
        # Aumento de 50%
        self.assertEqual(calcular_variacao_faturamento(faturamentos, '2/22'), 50.0)

    def test_variacao_queda_negativa(self):
        faturamentos = [('1/22', 1000.0), ('2/22', 800.0)]
        # Queda de 20%
        self.assertEqual(calcular_variacao_faturamento(faturamentos, '2/22'), -20.0)

    def test_variacao_erro_primeiro_mes(self):
        faturamentos = [('1/22', 1000.0), ('2/22', 1500.0)]
        # Não há mês anterior para comparar com '1/22'
        with self.assertRaises(ValueError):
            calcular_variacao_faturamento(faturamentos, '1/22')

if __name__ == '__main__':
    unittest.main()