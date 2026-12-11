
# LISTA DE CLIENTES
import sqlite3


class Clientes:
    """Gerencia os dados dos clientes armazenados no SQLite."""

    def __init__(self, banco="clientes.db"):
        self.conexao = sqlite3.connect(banco)
        self.cursor = self.conexao.cursor()
        self._criar_tabela()

    def _criar_tabela(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL,
            telefone TEXT NOT NULL
        )
        """)
        self.conexao.commit()

    def cadastrar(self, nome, idade, telefone):
        nome = nome.strip()
        telefone = telefone.strip()
        if not nome:
            raise ValueError("O nome não pode estar vazio.")
        if idade < 0:
            raise ValueError("A idade não pode ser negativa.")

        self.cursor.execute("""
            INSERT INTO clientes (nome, idade, telefone)
            VALUES (?, ?, ?)
        """, (nome, idade, telefone))
        self.conexao.commit()
        return self.cursor.lastrowid

    def listar(self):
        self.cursor.execute("SELECT id, nome, idade, telefone FROM clientes ORDER BY id")
        return self.cursor.fetchall()

    def consultar(self, nome):
        self.cursor.execute("""
            SELECT id, nome, idade, telefone
            FROM clientes
            WHERE LOWER(TRIM(nome)) = ?
        """, (nome.strip().lower(),))
        return self.cursor.fetchall()

    def atualizar(self, cliente_id, novo_nome, nova_idade, novo_telefone):
        novo_nome = novo_nome.strip()
        novo_telefone = novo_telefone.strip()
        if not novo_nome:
            raise ValueError("O nome não pode estar vazio.")
        if nova_idade < 0:
            raise ValueError("A idade não pode ser negativa.")

        self.cursor.execute("""
            UPDATE clientes
            SET nome = ?, idade = ?, telefone = ?
            WHERE id = ?
        """, (novo_nome, nova_idade, novo_telefone, cliente_id))
        self.conexao.commit()
        return self.cursor.rowcount > 0

    def excluir(self, nome):
        self.cursor.execute("DELETE FROM clientes WHERE LOWER(TRIM(nome)) = ?", (nome.strip().lower(),))
        self.conexao.commit()
        return self.cursor.rowcount

    def fechar(self):
        self.conexao.close()


def ler_idade(mensagem):
    while True:
        try:
            idade = int(input(mensagem))
            if idade < 0:
                print("Erro: idade não pode ser negativa.")
            else:
                return idade
        except ValueError:
            print("Erro: digite apenas números.")


def imprimir_cliente(cliente):
    print("ID:", cliente[0])
    print("Nome:", cliente[1])
    print("Idade:", cliente[2])
    print("Telefone:", cliente[3])
    print("-----------------------------")


clientes = Clientes()
opcao = ""

while opcao != "0":
    print("\n==== SISTEMA DE CLIENTES ====")
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Consultar cliente")
    print("4 - Excluir cliente")
    print("5 - Atualizar cliente")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        nome = input("Digite o nome: ").strip()
        idade = ler_idade("Digite a idade: ")
        telefone = input("Digite o telefone: ").strip()
        try:
            clientes.cadastrar(nome, idade, telefone)
            print("Cliente cadastrado com sucesso!")
        except ValueError as erro:
            print("Erro:", erro)

    elif opcao == "2":
        print("\n=== CLIENTES CADASTRADOS ===")
        lista = clientes.listar()
        if not lista:
            print("Nenhum cliente cadastrado.")
        else:
            for cliente in lista:
                imprimir_cliente(cliente)

    elif opcao == "3":
        nome_busca = input("Digite o nome do cliente a ser buscado: ").strip()
        resultados = clientes.consultar(nome_busca)
        if resultados:
            print("\n=== CLIENTES ENCONTRADOS ===")
            for cliente in resultados:
                imprimir_cliente(cliente)
        else:
            print("Cliente não encontrado.")

    elif opcao == "4":
        nome_busca = input("Digite o nome do cliente que deseja excluir: ").strip()
        quantidade = clientes.excluir(nome_busca)
        if quantidade:
            print("Cliente excluído com sucesso!")
        else:
            print("Cliente não encontrado.")

    elif opcao == "5":
        nome_busca = input("Digite o nome do cliente que deseja atualizar: ").strip()
        encontrados = clientes.consultar(nome_busca)
        if not encontrados:
            print("Cliente não encontrado.")
        else:
            cliente = encontrados[0]
            novo_nome = input("Digite o novo nome: ").strip()
            nova_idade = ler_idade("Digite a nova idade: ")
            novo_telefone = input("Digite o novo telefone: ").strip()
            try:
                if clientes.atualizar(cliente[0], novo_nome, nova_idade, novo_telefone):
                    print("Cliente atualizado com sucesso!")
                else:
                    print("Cliente não encontrado.")
            except ValueError as erro:
                print("Erro:", erro)

    elif opcao == "0":
        print("Saindo do sistema...")

    else:
        print("Opção inválida!")

clientes.fechar()
print("Programa encerrado.")
