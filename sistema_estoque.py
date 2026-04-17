import sqlite3



def repor_estoque(produtos):
    # Retorna a contagem de itens com quantidade < 5
    return len([p for p in produtos if p[1] < 5])

def calcular_percentual_vendas(vendas):
    if not vendas:
        return []
    
    total_volume = sum(v[2] for v in vendas)
    quantidades_por_produto = {}
    
    for _, id_produto, qtd in vendas:
        quantidades_por_produto[id_produto] = quantidades_por_produto.get(id_produto, 0) + qtd
        
    return [(id_p, (qtd / total_volume) * 100) for id_p, qtd in quantidades_por_produto.items()]

def calcular_arrecadacao_mensal(vendas):
    # Soma o valor_total (índice 1 da tupla)
    return sum(v[1] for v in vendas)

def calcular_variacao_faturamento(faturamentos, mes_busca):
    # Encontra o índice do mês solicitado
    for i, (mes, valor) in enumerate(faturamentos):
        if mes == mes_busca:
            if i == 0:
                raise ValueError("Não há mês anterior para comparação.")
            
            valor_anterior = faturamentos[i-1][1]
            variacao = ((valor - valor_anterior) / valor_anterior) * 100
            return variacao
    return None

def repor_estoque(produtos):
    return len([p for p in produtos if p[1] < 5])

def calcular_percentual_vendas(vendas):
    if not vendas: return []
    total_volume = sum(v[2] for v in vendas)
    quantidades = {}
    for _, id_p, qtd in vendas:
        quantidades[id_p] = quantidades.get(id_p, 0) + qtd
    return [(id_p, (qtd / total_volume) * 100) for id_p, qtd in quantidades.items()]

def calcular_arrecadacao_mensal(vendas):
    return sum(v[1] for v in vendas)

def calcular_variacao_faturamento(faturamentos, mes_busca):
    for i, (mes, valor) in enumerate(faturamentos):
        if mes == mes_busca:
            if i == 0: raise ValueError("Não há mês anterior para comparação.")
            v_ant = faturamentos[i-1][1]
            return ((valor - v_ant) / v_ant) * 100
    return None

# --- Novas Funções (Integração com Banco de Dados) ---

def filtrar_produtos(conexao, termo_busca):
    """Busca produtos por nome, código ou categoria (case-insensitive)."""
    cursor = conexao.cursor()
    # O sinal % em ambos os lados permite encontrar a string em qualquer parte do campo
    query = """
        SELECT * FROM Produto 
        WHERE LOWER(nome) LIKE LOWER(?) 
           OR LOWER(codigo) LIKE LOWER(?) 
           OR LOWER(categoria) LIKE LOWER(?)
    """
    termo = f"%{termo_busca}%"
    cursor.execute(query, (termo, termo, termo))
    return cursor.fetchall()

def listar_itens_venda(conexao, id_venda):
    """Retorna nomes dos produtos vinculados a uma venda específica."""
    cursor = conexao.cursor()
    query = """
        SELECT p.nome 
        FROM Produto p
        JOIN Produto_venda pv ON p.id = pv.id_produto
        WHERE pv.id_venda = ?
    """
    cursor.execute(query, (id_venda,))
    # Retorna apenas uma lista simples de strings com os nomes
    return [linha['nome'] for linha in cursor.fetchall()]

def listar_inventario_ordenado(conexao):
    """Lista todos os produtos ordenados por categoria e depois por nome."""
    cursor = conexao.cursor()
    query = "SELECT * FROM Produto ORDER BY categoria ASC, nome ASC"
    cursor.execute(query)
    return cursor.fetchall()

def buscar_vendas_por_responsavel(conexao, nome_busca):
    """Busca IDs de vendas filtrando pelo nome do responsável."""
    cursor = conexao.cursor()
    query = """
        SELECT v.id 
        FROM Venda v
        JOIN Usuario u ON v.id_responsavel = u.id
        WHERE LOWER(u.nome) LIKE LOWER(?)
    """
    termo = f"%{nome_busca}%"
    cursor.execute(query, (termo,))
    # Retorna uma lista de IDs (inteiros)
    return [linha['id'] for linha in cursor.fetchall()]