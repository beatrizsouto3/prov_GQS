import unittest
import sqlite3
# Importando as ferramentas de banco
from mock_db import criar_conexao, configurar_banco
# Importando as funções de lógica do arquivo principal do sistema
from sistema_estoque import (
    filtrar_produtos,
    listar_itens_venda,
    listar_inventario_ordenado,
    buscar_vendas_por_responsavel
)

class TestSistemaEstoqueDB(unittest.TestCase):

    def setUp(self):
        """Prepara o banco de dados mockado antes de cada teste."""
        self.conexao = criar_conexao()
        configurar_banco(self.conexao)
        self.popular_dados_expandidos()
        # Garantir que o SQLite retorne os resultados como dicionários (Row factories)
        # Isso facilita acessar r['nome'] em vez de r[0]
        self.conexao.row_factory = sqlite3.Row

    def popular_dados_expandidos(self):
        """Dados para cobrir busca, ordenação e FKs."""
        cursor = self.conexao.cursor()
        
        # Usuários
        usuarios = [
            ('Ana Beatriz', 'Parnamirim', 'Admin'),
            ('Mariana Silva', 'Natal', 'Vendedor')
        ]
        cursor.executemany("INSERT INTO Usuario (nome, endereco, tipo_usuario) VALUES (?,?,?)", usuarios)

        # Produtos
        produtos = [
            ('Detergente Limpante', 'LIM001', 'Limpeza', 5.0, 10),
            ('Desinfetante', 'LIM002', 'Limpeza', 8.0, 5),
            ('Arroz Branco', 'ALM001', 'Alimentos', 20.0, 15),
            ('Água Mineral', 'BEB001', 'Bebidas', 3.0, 50),
            ('Limpador Multiuso', 'LIM003', 'Limpeza', 12.0, 8)
        ]
        cursor.executemany("INSERT INTO Produto (nome, codigo, categoria, preco, quantidade) VALUES (?,?,?,?,?)", produtos)

        # Vendas (ID 1 para Ana, ID 2 para Mariana)
        cursor.execute("INSERT INTO Venda (id_responsavel, total) VALUES (1, 25.0)")
        cursor.execute("INSERT INTO Venda (id_responsavel, total) VALUES (2, 30.0)")
        
        # Itens (Vinculando produtos às vendas)
        itens = [(1, 1, 2), (3, 1, 1), (2, 2, 1)]
        cursor.executemany("INSERT INTO Produto_venda (id_produto, id_venda, quantidade) VALUES (?,?,?)", itens)
        
        self.conexao.commit()

    def tearDown(self):
        self.conexao.close()

    def test_filtrar_produtos_parcial(self):
        # Busca 'limp' deve achar 'Detergente Limpante', 'Limpador Multiuso' e 'Desinfetante'
        # (Desinfetante entra porque sua categoria é 'Limpeza' e o código é 'LIM002')
        resultados = filtrar_produtos(self.conexao, "limp")
        nomes = [r['nome'] for r in resultados]
        
        # Agora esperamos 3 resultados
        self.assertEqual(len(nomes), 3) 
        self.assertIn('Detergente Limpante', nomes)
        self.assertIn('Limpador Multiuso', nomes)
        self.assertIn('Desinfetante', nomes) # Adicionamos a verificação dele

    def test_listar_itens_venda(self):
        itens = listar_itens_venda(self.conexao, 1)
        self.assertIn('Detergente Limpante', itens)
        self.assertIn('Arroz Branco', itens)

    def test_ordenacao_inventario(self):
        inventario = listar_inventario_ordenado(self.conexao)
        categorias = [p['categoria'] for p in inventario]
        nomes = [p['nome'] for p in inventario]
        # Ordem: Alimentos -> Bebidas -> Limpeza
        self.assertEqual(categorias, ['Alimentos', 'Bebidas', 'Limpeza', 'Limpeza', 'Limpeza'])
        self.assertEqual(nomes[2], 'Desinfetante')

    def test_buscar_vendas_por_responsavel_parcial(self):
        ids_vendas = buscar_vendas_por_responsavel(self.conexao, "Ana")
        self.assertIn(1, ids_vendas) # Ana Beatriz
        self.assertIn(2, ids_vendas) # Mariana
        self.assertEqual(len(ids_vendas), 2)

if __name__ == '__main__':
    unittest.main()