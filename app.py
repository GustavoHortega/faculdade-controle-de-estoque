# imports
import os
from datetime import datetime

# Dicionario de estoque com 10 itens
estoque = {
    1: {"nome": "Papel A4", "quantidade": 9},
    2: {"nome": "Caneta", "quantidade": 5},
    3: {"nome": "Lápis", "quantidade": 8},
    4: {"nome": "Borracha", "quantidade": 12},
    5: {"nome": "Régua", "quantidade": 3},
    6: {"nome": "Marcador", "quantidade": 7},
    7: {"nome": "Caderno", "quantidade": 15},
    8: {"nome": "Agenda", "quantidade": 4},
    9: {"nome": "Tesoura", "quantidade": 6},
    10: {"nome": "Cola", "quantidade": 9},
}

# Dicionário para armazenar o histórico de movimentações
movimentacoes = {}


# Função para registrar uma movimentação no histórico
def registra_movimentacao(movimentacao, item_id, quantidade, responsavel=None):
    if movimentacao in ("entrada", "saida"): # Verifica se o parametro movimentacao informado na função está correto.
        data = datetime.now().strftime("%d/%m/%Y %H:%M:%S") # Captura data atual.

        descricao = ( # Valida qual o tipo de operação e atribui descrição correta a variavel descricao.
            "Saída de material"
            if movimentacao == "saida"
            else "Entrada de material"
        )

        registro = "" # Define registro como vazio.

        if responsavel: # Verifica se o parametro responsavel existe.
            registro += f"Responsável: {responsavel}\n" # Adiciona o valor responsavel no final da variavel registro

        registro += ( # Atribui os demais valores vindos dos parametros da função
            f"Quantidade: {quantidade}\n"
            f"Produto: {estoque[item_id]['nome']}\n"
            f"Movimentação: {descricao}\n"
            f"Data: {data}\n"
        )

        movimentacoes[len(movimentacoes) + 1] = registro # Registra as informações no dicionario de movimentações


# Função para limpar a tela do terminal
def limpa_tela():
    os.system("cls" if os.name == "nt" else "clear")


# Função para exibir o estoque
def mostrar_estoque(transacao):
    limpa_tela()

    # Valida o tipo de transação e atribui o cabeçalho adequado.
    if transacao == "entrada":
        cabecalho = "=== Adicionar Quantidade ==="
    elif transacao == "saida":
        cabecalho = "=== Retirar Quantidade ==="
    elif transacao == "consulta":
        cabecalho = "=== Consulta de Estoque ==="
    elif transacao == "historico":
        cabecalho = "=== Histórico de Movimentações ==="
    else:
        cabecalho = "====== Estoque ======"

    # Mostra o cabeçalho.
    print(cabecalho)
    print(f"{'ID':<5}{'Nome':<20}{'Quantidade':<10}") # Define cabeçalho da tabela com largura fixa

    for item_id, item_info in estoque.items(): # Loop que mostra todos os itens contidos no dicionário de estoque
        print(f"{item_id:<5}{item_info['nome']:<20}{item_info['quantidade']:<10}")


# Função para consultar o estoque
def consulta_estoque():
    mostrar_estoque("consulta")
    input("\nPressione Enter para voltar ao menu...")


# Função para adicionar quantidade a um item
def adicionar_item():
    while True: # Executa a função em loop enquanto verdadeiro
        mostrar_estoque("entrada")

        try: # O código executado dentro deste bloco try evita que o programa seja encerrado em caso de erro (Captura o erro )
            item_id = int(input("Digite o ID do item que deseja adicionar: ")) # Recebe o ID do item

            if item_id not in estoque: # Valida se o ID existe no dicionário do estoque
                print("ID do item inválido.")
                input("Pressione Enter para tentar novamente...")
                continue # Volta ao incio do loop.

            quantidade = int(input("Digite a quantidade a ser adicionada: ")) # Recebe a quantidade a ser adicionada

            if quantidade <= 0: # Valida se a quantidade é maior que 0
                print("A quantidade deve ser maior que zero.")
                input("Pressione Enter para tentar novamente...")
                continue  # Volta ao inicio do loop.

            estoque[item_id]["quantidade"] += quantidade # Atualiza o estoque adicionando a quantidade atual coma quantidade inserida

            registra_movimentacao("entrada", item_id, quantidade) # Registra a movimentação de entrada do histórico

            print(f"{quantidade} unidades de {estoque[item_id]['nome']} adicionadas ao estoque.") #Informa as quantidades adicionadas na tela
            input("\nPressione Enter para voltar ao menu...")
            break # Interrompe o loop.

        except ValueError: # Tratamento de erros do bloco try
            print("Digite apenas números.")
            input("Pressione Enter para tentar novamente...")


# Função para retirar quantidade de um item
def retirar_item():
    while True: # Executa a função em loop enquanto verdadeiro.
        mostrar_estoque("saida")

        responsavel = input("Digite seu nome: ").strip() # Recebe nome do resposável pela retirada tratando espaços em branco

        if not responsavel: # Valida se nome do responsavel foi digitado.
            print("Informe o responsável.")
            input("Pressione Enter para tentar novamente...")
            continue # Retorna ao inicio do loop

        try: # O código executado dentro deste bloco try evita que o programa seja encerrado em caso de erro (Captura o erro )
            item_id = int(input("Digite o ID do item que deseja retirar: ")) # Recebe ID do produto a ser retirado

            if item_id not in estoque: # Valida se o ID informado existe no estoque ou não foi digitado incorretamente
                print("ID do item inválido.")
                input("Pressione Enter para tentar novamente...")
                continue # Retorna ao inicio do loop

            quantidade = int(input("Digite a quantidade a ser retirada: ")) # Recebe quantidade a ser retirada

            if quantidade <= 0: # Valida se a quantidade é maior que 0
                print("A quantidade deve ser maior que zero.")
                input("Pressione Enter para tentar novamente...")
                continue # Retorna ao inicio do loop

            if quantidade > estoque[item_id]["quantidade"]: # Valida se a quantidade a ser retirada é menor que a quantidade dispinível em estoque
                print(
                    f"Você só poderá retirar até {estoque[item_id]['quantidade']} unidades de {estoque[item_id]['nome']}."
                )
                input("Pressione Enter para tentar novamente...")
                continue # Retorna ao inicio do loop

            estoque[item_id]["quantidade"] -= quantidade # Realizad a retirada no dicionario estoque

            registra_movimentacao("saida", item_id, quantidade, responsavel) # Registra a movimentação de saida no histórico

            # Mostra quantidade retirada na tela
            print(f"{quantidade} unidades de {estoque[item_id]['nome']} retiradas do estoque.")
            input("\nPressione Enter para voltar ao menu...")
            break # Finaliza o loop

        except ValueError: # Trata os erros do bloco try
            print("Digite apenas números.")
            input("Pressione Enter para tentar novamente...")


# Função para consultar o histórico de movimentações
def consulta_historico():
    while True:
        mostrar_estoque("historico")

        if not movimentacoes: # Valida se existem movimentações no histórico
            print("\nNenhuma movimentação registrada.")
            input("\nPressione Enter para voltar ao menu...")
            break # Interrompo o loop

        entrada = input("Digite o ID do item ou pressione Enter para visualizar todas as movimentações: ") # Recebe o ID do produto

        if entrada == "": # Mostra todas as transações cado nenhum produto seja selecionado
            limpa_tela()

            for movimentacao in movimentacoes.values():
                print(movimentacao)

            input("Pressione Enter para voltar ao menu...")
            break # Interrompe o loop

        try: # O código executado dentro deste bloco try evita que o programa seja encerrado em caso de erro (Captura o erro )
            item_id = int(entrada) # Atribui entrada a variavel de ID

            if item_id not in estoque: # Verifica se o ID do produto existe no dicionário estoque ou foi digitado corretamente
                print("ID inválido.")
                input("Pressione Enter para tentar novamente...")
                continue # Retorna ao inicio do loop

            limpa_tela()

            for movimentacao in movimentacoes.values(): # Mostra todas as movimentações do produto filtrado
                if f"Produto: {estoque[item_id]['nome']}" in movimentacao:
                    print(movimentacao)

            input("Pressione Enter para voltar ao menu...")
            break # Interrompe o loop

        except ValueError: # Trata os erros do bloco try
            print("Digite apenas números.")
            input("Pressione Enter para tentar novamente...")


# Função para exibir o menu principal
def menu():
    while True: # Executa a função em loop enquanto verdadeiro
        limpa_tela()

        # Mostra o menu de opções na tela
        print("=== Menu ===")
        print("1. Consultar estoque")
        print("2. Adicionar item")
        print("3. Retirar item")
        print("4. Histórico de movimentações")
        print("5. Sair")

        seletor = input("Escolha uma opção: ") # Recebe opção para a seleção

        # Chama a função selecionada no menu
        if seletor == "1":
            consulta_estoque()
        elif seletor == "2":
            adicionar_item()
        elif seletor == "3":
            retirar_item()
        elif seletor == "4":
            consulta_historico()
        elif seletor == "5":
            print("Saindo do programa...")
            break
        else: # Mensagem caso a opção seja invalida
            print("Opção inválida.")
            input("Pressione Enter para tentar novamente...")


menu() # Inicia a aplicação
