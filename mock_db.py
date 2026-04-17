import sqlite3

def criar_conexao():
    """Cria uma conexão com um banco de dados SQLite em memória."""
    # Usar ':memory:' garante que o banco seja limpo a cada execução
    conexao = sqlite3.connect(':memory:')
    return conexao

def configurar_banco(conexao):
    """Cria as tabelas necessárias no banco de dados mockado."""
    cursor = conexao.cursor()

    # Tabela Usuario
    cursor.execute('''
        CREATE TABLE Usuario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            endereco TEXT,
            tipo_usuario TEXT NOT NULL
        )
    ''')

    # Tabela Produto
    cursor.execute('''
        CREATE TABLE Produto (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            codigo TEXT UNIQUE NOT NULL,
            categoria TEXT,
            preco REAL NOT NULL,
            quantidade INTEGER NOT NULL
        )
    ''')

    # Tabela Venda
    cursor.execute('''
        CREATE TABLE Venda (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_responsavel INTEGER NOT NULL,
            total REAL NOT NULL,
            FOREIGN KEY (id_responsavel) REFERENCES Usuario (id)
        )
    ''')

    # Tabela Produto_venda (Relacionamento N:N entre Produto e Venda)
    cursor.execute('''
        CREATE TABLE Produto_venda (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_produto INTEGER NOT NULL,
            id_venda INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            FOREIGN KEY (id_produto) REFERENCES Produto (id),
            FOREIGN KEY (id_venda) REFERENCES Venda (id)
        )
    ''')

    conexao.commit()

def popular_dados_teste(conexao):
    """Insere dados iniciais para facilitar os testes de integração."""
    cursor = conexao.cursor()
    
    # Inserindo um usuário (ex: Vendedor)
    cursor.execute("INSERT INTO Usuario (nome, endereco, tipo_usuario) VALUES (?, ?, ?)",
                   ('Ana Beatriz', 'Parnamirim, RN', 'Administrador'))
    
    # Inserindo produtos iniciais
    produtos = [
        ('Arroz 5kg', 'ARR001', 'Alimentos', 25.50, 10),
        ('Feijão 1kg', 'FEI002', 'Alimentos', 8.90, 3), # Abaixo de 5 para o teste de reposição
        ('Azeite Extra Virgem', 'AZE003', 'Óleos', 32.00, 2) # Abaixo de 5
    ]
    cursor.executemany("INSERT INTO Produto (nome, codigo, categoria, preco, quantidade) VALUES (?, ?, ?, ?, ?)", 
                       produtos)
    
    conexao.commit()