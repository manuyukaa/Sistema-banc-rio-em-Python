opcao = int(input('informe uma opção: [1] Sacar [2] Extrato'))

if opcao == 1:
    valor = float(input('informe a quantia para o saque: '))

elif opcao == 2:
    print('exibindo o extrato...')
else:
    print('opção inválida')    