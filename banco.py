

saldo = 0
valor_limite = 500
limite_saque = 3
saques = 0
extrato = []

print(f"saldo inicial {saldo:.2f}")

while True:

    print("##### Banco do Vorcaro  #####")
    print("1 - consultar saldo")
    print("2 - depositar")
    print("3 - sacar")
    print("4 - ver extrato")
    print("5 - sair")

    opcao = input("escolha uma opcao acima :\n")

    if opcao == "5":
        print(f"Opcao esolhida {opcao}\nobrigado por utilizar nosso Banco")
        break
    elif opcao == "2":
        valor = float(input("Informe o valor do Deposito R$ : "))

        if valor > 0:
            confirm = input(f" Para Confirmar o valor do deposito de R$ {valor:.2f} Reais Digite: \n 1 - sim \n 2 - nao\n")
            if confirm == "1":
                saldo += valor
                extrato.append(f"Deposito R$ {valor:.2f}")
                print("Despisito Realizado com Sucesso!!")
            else:
                print("Deposito Cancelado")

        else:
            print(f"o Valor: {valor} Deve ser Positivo!!")
    elif opcao == "1":
        print(f"Saldo: {saldo:.2f} reais")

    elif opcao == "3":
        if saques >= limite_saque:
            print("Limite de Saques Atingidos")
        else:
            valor = float(input("Informe o valor do saque R$ : \n"))
            if valor <= 0:
                print("O Valor Deve ser Positivo!!")
            elif valor > saldo:
                    print("Sem limite Disponivel")
            elif valor > valor_limite:
                    print(f" o Limite de Saque e de R$ {valor_limite:.2f}")
            else:
                confirm = input(f" Para Confirmar o valor do Saque de R$ {valor:.2f} Reais Digite: \n 1 - sim \n 2 - nao\n")
                if confirm == "1":
                    saldo -=valor
                    extrato.append(f"saque R$ {valor:.2f}")
                    saques += 1
                    print("Saque Realizado com Sucesso!!")
                else:
                    print("Saque Cancelado")

    elif opcao == "4":
        print("#### EXTRATO ####")
        if len(extrato) == 0:
            print("Nenhuma Movimentacao Registrada")

        else:
            for operacao in extrato:
                print(operacao)
        print(f"saldo R$ {saldo :.2f} ")
    else:
        print("Opcao Invalida, Tente Novamente!!")

