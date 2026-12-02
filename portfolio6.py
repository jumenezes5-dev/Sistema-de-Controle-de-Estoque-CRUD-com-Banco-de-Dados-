# Sistema de Controle de Estoque (CRUD com Banco de Dados)
import sqlite3

conexao = sqlite3.connect("estoque.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    quantidade INTEGER NOT NULL,
    preco REAL NOT NULL
)
""")
conexao.commit()

def cadastrar_produto():
    # PERSONALIZAÇÃO 1: Proteção contra erro de digitação (try/except)
    try:
        nome = input("Nome do produto: ").strip()
        quantidade = int(input("Quantidade em estoque: "))
        preco = float(input("Preço unitário (use ponto, ex: 19.90): "))
        
        cursor.execute("INSERT INTO produtos (nome, quantidade, preco) VALUES (?, ?, ?)", (nome, quantidade, preco))
        conexao.commit()
        print("✅ Produto cadastrado com sucesso!\n")
    except ValueError:
        print("❌ Erro: Digite apenas números válidos para quantidade e preço!\n")

def listar_produtos(filtro=""):
    if filtro:
        cursor.execute("SELECT * FROM produtos WHERE nome LIKE ?", (f"%{filtro}%",))
    else:
        cursor.execute("SELECT * FROM produtos")
        
    produtos = cursor.fetchall()
    print("\n--- LISTA DE PRODUTOS ---")
    if not produtos:
        print("Nenhum produto encontrado.")
    for p in produtos:
        # PERSONALIZAÇÃO 2: Alerta visual de estoque baixo
        alerta = " ⚠️ ESTOQUE BAIXO!" if p[2] < 5 else ""
        print(f"ID: {p[0]} | Nome: {p[1]} | Qtd: {p[2]}{alerta} | Preço: R$ {p[3]:.2f}")
    print("-------------------------\n")

def buscar_produto():
    # PERSONALIZAÇÃO 3: Busca por nome
    termo = input("Digite o nome (ou parte do nome) do produto: ")
    listar_produtos(filtro=termo)

def atualizar_quantidade():
    listar_produtos()
    try:
        id_prod = int(input("Digite o ID do produto: "))
        nova_qtd = int(input("Nova quantidade: "))
        cursor.execute("UPDATE produtos SET quantidade = ? WHERE id = ?", (nova_qtd, id_prod))
        conexao.commit()
        print("✅ Quantidade atualizada!\n")
    except ValueError:
        print("❌ Erro: Digite apenas números inteiros!\n")

def excluir_produto():
    listar_produtos()
    try:
        id_prod = int(input("Digite o ID do produto para excluir: "))
        cursor.execute("DELETE FROM produtos WHERE id = ?", (id_prod,))
        conexao.commit()
        print("🗑️ Produto removido!\n")
    except ValueError:
        print("❌ Erro: Digite um ID válido!\n")

while True:
    print("=== CONTROLE DE ESTOQUE INTELIGENTE ===")
    print("1. Cadastrar produto")
    print("2. Listar todos os produtos")
    print("3. Buscar produto por nome")
    print("4. Atualizar estoque")
    print("5. Excluir produto")
    print("6. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        listar_produtos()
    elif opcao == "3":
        buscar_produto()
    elif opcao == "4":
        atualizar_quantidade()
    elif opcao == "5":
        excluir_produto()
    elif opcao == "6":
        print("Saindo do sistema...")
        break
    else:
        print("❌ Opção inválida!\n")

conexao.close()

