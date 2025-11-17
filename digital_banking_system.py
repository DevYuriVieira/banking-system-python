conta1 = {
    "usuario": "admin",
    "saldo": 0,
    "senha": 123456,
    "id": 0
}
lista_de_contas = [conta1]

conta_ativa = None
conta_encontrada = False


def saldo(conta):
    print("Seu saldo atual é:", conta["saldo"])

def saque(conta):
    valor = float(input("Digite um valor de saque: "))
    if valor <= conta["saldo"]:
        conta["saldo"] -= valor
        print(f"Saque realizado. Novo saldo: {conta['saldo']}")
    else:
        print("Saldo insuficiente.")


def deposito(conta):
    valor = float(input("Digite um valor de depósito: "))
    if valor > 0:
        conta["saldo"] += valor
        print(f"Depósito realizado. Novo saldo: {conta['saldo']}")
    else:
        print("Valor inválido.")


def extrato(conta):
    print("\nSeu extrato (simplificado):")
    print(f"Saldo atual: {conta['saldo']}")


def criarConta():
    usuario = input("Digite um nome de usuário: ")
    senha = int(input("Digite uma senha: "))

    nova_conta = {
        "usuario": usuario,
        "senha": senha,
        "saldo": 0,
        "id": len(lista_de_contas)
    }

    lista_de_contas.append(nova_conta)
    print("Conta criada com sucesso! Seu ID é:", nova_conta["id"])


def loginBanco():
    global conta_encontrada, conta_ativa

    id_conta = int(input("Digite o ID da sua conta: "))

    for conta in lista_de_contas:
        if conta["id"] == id_conta:
            senha_digitada = int(input("Digite sua senha: "))
            if senha_digitada == conta["senha"]:
                print(f"Seja bem-vindo, {conta['usuario']}!")
                conta_encontrada = True
                conta_ativa = conta
                return
            else:
                print("Senha incorreta.")
                return

    print("Conta não encontrada.")
    criar = input("Deseja criar uma conta? (s/n): ")
    if criar.lower() == "s":
        criarConta()

while True:

    if not conta_ativa:   
        loginBanco()
        if not conta_ativa:
            continue

    menu = int(input("1-Saldo | 2-Saque | 3-Depósito | 4-Extrato | 5-Sair → "))

    match menu:
        case 1:
            saldo(conta_ativa)
        case 2:
            saque(conta_ativa)
        case 3:
            deposito(conta_ativa)
        case 4:
            extrato(conta_ativa)
        case 5:
            print("Saindo...")
            break
        case _:
            print("Opção inválida.")
            continue

    
    

    



        