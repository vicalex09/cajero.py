intentos = 3
saldo = 1000
codigo = 1234
op = 0
def saldo_act(saldo):
    print("susaldo actual es de: ", saldo)
def retirar(saldo):
    print ("ingrese el saldo a retirar")
    retiro = int(input(""))
    if retiro > saldo:
        print("saldo insuficiente")
    else:
        saldo = saldo - retiro
    return saldo
def depositar(saldo):
    print ("ingrese el saldo a depositar")
    deposito = int(input("")) 
    if deposito <= 0:
        print("no se puederealisar esta operacion")
    else:
        saldo = saldo + deposito        
    return saldo
while intentos != 0:
    print("ingrese su codigo: ")
    code = int(input(""))

    if code == codigo:
        while op != 4 :
            print("cajero bancario ")
            print("1.-consultar saldo")
            print("2.-retirar saldo")
            print("3.-depositar saldo")
            print("4.-salir")
            op = int(input(""))
            if op == 1:
                saldo_act(saldo)
            elif op == 2:
                saldo = retirar(saldo)
                saldo_act(saldo)
            elif op == 3:
                saldo= depositar(saldo)
                saldo_act(saldo)

            if op == 4 :
                exit()
                
    elif code != codigo:
        print("error")
        intentos -= 1
        print("intentos restantes: ", +intentos)
if intentos == 0:
    print("llamando a seguridad")         