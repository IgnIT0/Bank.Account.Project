usuarios = {}

def criar_usuario():
    
    print("\n=====Criar Conta=====")
    nome = input("Usuario: ")
    
    if nome in usuarios:
        print("Usuario já existente!")
        return
    
    senha = int(input("Senha: "))
    
    usuarios[nome] = {
        
        "Senha": senha,
        "Saldo": 0.0,
        "Histórico":[]
    }
    
    print("\nConta Criada com Sucesso!")
 
def login():
    
    print("\n====Login====")
    nome = input("Usuario: ")
    senha = int(input("Senha: "))
    
    if nome in usuarios and usuarios[nome]["Senha"] == senha:
        print("\nLogin realizado")
        return nome
    else:
        print("\nusuario ou senha incorretos!")
        return None
    
def deposito_conta(nome):
    
    deposito = float(input("\nValor a ser depositado R$"))
    usuarios[nome]["Saldo"] += deposito
    usuarios[nome]["Histórico"].append(f"Deposito: +R${deposito}")
    print("\nDeposito de R$", deposito,"confirmado")
    
def saque_conta(nome):
    
    saque = float(input("\nValor a ser sacado: R$"))
    if saque <= usuarios[nome]["Saldo"]:
        usuarios[nome]["Saldo"] -= saque
        usuarios[nome]["Histórico"].append(f"Sacado: -R${saque}")
        print("R$", saque, "sacado com sucesso")
    else:
        print("\nSaldo insuficiente!")
        
def historico_conta(nome):
    
    print("\nSaldo e Movimentação:")
    print("\nR$",usuarios[nome]["Saldo"])
    for item in usuarios[nome]["Histórico"]:
        print("\n-", item)

while True:
    
   print("\n=====Acesso a Conta=====")
   print("1.Criar Conta")
   print("2.Login")
   print("0.Sair")
   print("========================")
   
   op = int(input("menu: "))
   
   if op == 1:
        criar_usuario()
       
   elif op == 2:
        user = login()
        
        if user:
            
            while True:
                
                print(f"\n=====Conta de {user}=====")
                print("1.Deposito")
                print("2.Saque")
                print("3.Conta")
                print("0.Sair")
                print("==========================")
    
                menu = int(input("\nMenu: "))
    
                if menu == 1:
                    deposito_conta(user)
        
                elif menu == 2:
                    saque_conta(user)
        
                elif menu == 3:
                    historico_conta(user)
        
                elif menu == 0:
                    print("\nLogout")
                    break
            
   elif op == 0:
        print("\nEncerrando...")
        break
