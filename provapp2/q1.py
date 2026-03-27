somap=0
ctpar=0
somai=0
ctimpar=0
while True:
    num= int(input("Digite um numero, e digite 0 para sair da repetição:"))
    if num == 0:
        break
    if num % 2 == 0:
            somap = somap + num
            ctpar = ctpar + 1
    else:
            somai = somai + num
            ctimpar = ctimpar + 1

    
print("Média dos pares:", somap/ctpar)
print("Média dos ímpares:", somai/ctimpar)