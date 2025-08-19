menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
"""

saldo = 0
limite = 500
extrato = ''
numero_saques = 0
LIMITE_SAQUES = 3

while True:
    opcao = input(menu)


    if opcao == 'd':
        valor = float(input("Digite o valor do depósito: R$ "))
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
        else:
            print("Operação falhou! O valor informado é inválido.")


    elif opcao == 's':
        valor_saque = float(input("Informe o valor do saque: R$ "))

        if valor_saque <= 0:
            print("Operação falhou! O valor informado é inválido.")
        elif valor_saque > saldo:
            print("Saldo insuficiente para o saque.")
        elif valor_saque > limite:
            print("O valor do saque excede o limite permitido.")
        elif numero_saques >= LIMITE_SAQUES:
            print("Número máximo de saques atingido.")
        else:
            saldo -= valor_saque
            extrato += f"Saque: R$ {valor_saque:.2f}\n"
            numero_saques += 1
            print(f"Saque de R$ {valor_saque:.2f} realizado com sucesso!")

    elif opcao == 'e':
        print("\n========== EXTRATO ==========")
        if extrato == '':
            print("Não foram realizadas movimentações.")
        else:
            print(extrato)
        print(f"Saldo atual: R$ {saldo:.2f}")
        print("==============================\n")

    elif opcao == 'q':
        print("Saindo do sistema. Até mais!")
        break

    else:
        print("Operação inválida, escolha novamente alguma opção.")
