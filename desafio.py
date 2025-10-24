import time

menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
[c] Criar Usuário
[l] Listar Usuário
[CC] Criar Conta Corrente

=> """

saldo = 1000
limite = 10000
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
UsuariosX = []
ContaCorrente = []

while True:
    opcao = input(menu)

    def criaConta(Usuarios, cpf_informado):
        # Procura o usuário na lista de dicionários
        usuario_encontrado = None
        for usuario in UsuariosX:
            if usuario["cpf"] == cpf_informado:
                usuario_encontrado = usuario
                break

        if usuario_encontrado:
            numero_conta = len(ContaCorrente) + 1
            conta = {
                "numero_conta": numero_conta,
                "Nome": usuario_encontrado["nome"],
                "CPF": usuario_encontrado["cpf"],
                "agencia": "0001"
            }
            ContaCorrente.append(conta)
            print(f"Conta criada com sucesso para {usuario_encontrado['nome']}! Número da conta: {numero_conta}, Numero da Agencia: {'agencia'}")
            time.sleep(2)
            return conta
        else:
            print(f"Usuário não encontrado para criar Conta Corrente. CPF informado: {cpf_informado}")


    def Sacar(saldo, valor, extrato, limite, numero_saques, limite_saques):
        excedeu_saldo = valor > saldo

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= limite_saques

        if excedeu_saldo:
            print("Operação falhou! Você não tem saldo suficiente.")

        elif excedeu_limite:
            print("Operação falhou! O valor do saque excede o limite.")

        elif excedeu_saques:
            print("Operação falhou! Número máximo de saques excedido.")

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1
            print(f'Saque feito com sucesso, seu saldo atual é: R$ {saldo:.2f}\n{extrato}')
            time.sleep(2)
            return saldo, extrato

        else:
            print("Operação falhou! O valor informado é inválido.")
    def Deposito(saldo, valor, extrato):
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
            print(f'Depósito feito com sucesso, seu saldo atual é: R$ {saldo:.2f}\n{extrato}')
            time.sleep(2)
            return saldo, extrato

        else:
            print("Operação falhou! O valor informado é inválido.")
            time.sleep(2)

    def Extrato(saldo, extrato):
        print("\n================ EXTRATO ================")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo: R$ {saldo:.2f}")
        print("==========================================") 
        time.sleep(2)

    def criaUsuario(nome, data_de_nascimento, cpf, endereco):
        cpf_formatado = cpf.replace(".", "").replace("-", "")
        cpf_formatado = str(cpf_formatado)
        usuario = {
            "nome": nome,
            "data_de_nascimento": data_de_nascimento,
            "cpf": cpf_formatado,
            "endereco": {
                "logradouro": endereco[0],
                "numero": endereco[1],
                "bairro": endereco[2],
                "cidade": endereco[3],
                "estado": endereco[4]
            }
        }
    
        return usuario

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = Deposito(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = Sacar(saldo = saldo, valor = valor, extrato = extrato, limite = limite, numero_saques = numero_saques, limite_saques = LIMITE_SAQUES)

    elif opcao == "e":
        informacao = Extrato(saldo, extrato = extrato)

    elif opcao == "q":
        break
    elif opcao == 'c':
        nome = input("Informe o nome do usuário: ")
        data_de_nascimento = input("Informe a data de nascimento do usuário (DD/MM/AAAA): ")
        cpf = input("Informe o CPF do usuário (XXX.XXX.XXX-XX): ")
        print('================== Endereço =================')
        print("Informe o endereço do usuário:")
        logradouro = input("Logradouro: ")
        numero = input("Número: ")
        bairro = input("Bairro: ")
        cidade = input("Cidade: ")
        estado = input("Estado: ")
        endereco = [logradouro, numero, bairro, cidade, estado]

        usuario = criaUsuario(nome, data_de_nascimento, cpf, endereco)
        UsuariosX.append(usuario)
        print("Usuário criado com sucesso!")
        print("Retornando ao menu principal...")
        time.sleep(2)
    elif opcao == 'l':
        cpf = input("Informe o CPF do usuário (XXX.XXX.XXX-XX): ")
        usuario = next((u for u in UsuariosX if u["cpf"] == cpf), None)

        if usuario:
            print("=== Dados do Usuário ===")
            for chave, valor in usuario.items():
                if chave == "endereco":
                    print("Endereço:")
                    for endereco_chave, endereco_valor in valor.items():
                        print(f"  {endereco_chave}: {endereco_valor}")
                else:
                    print(f"{chave}: {valor}")
        else:
            print("Usuário não encontrado.")
    elif opcao == 'CC':
        nome = input("Informe o nome do usuário para criar a Conta Corrente: ")
        cpf = input("Informe o CPF do usuário para criar a Conta Corrente (XXX.XXX.XXX-XX): ")
        conta = criaConta(nome, cpf)
    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
    
    