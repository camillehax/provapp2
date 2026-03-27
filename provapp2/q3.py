ctcand1 = 0
ctcand2 = 0
ctcand3 = 0
nulos = 0
brancos = 0
while True:
    voto = int(input("Digite o voto (1,2,3,5,6 ou 0 para encerrar): "))
    if voto == 0:
        break

    if voto == 1:
        ctcand1= ctcand1+ 1
    elif voto == 2:
        ctcand2 = ctcand2+1
    elif voto == 3:
        ctcand3 = ctcand3+1
    elif voto == 5:
        nulos = nulos+1
    elif voto == 6:
        brancos = brancos+1


total = ctcand1 + ctcand2 + ctcand3 + nulos + brancos

if total > 0:
    porcnulos = (nulos / total) * 100
    porcbrancos = (brancos / total) * 100
else:
    porcnulos = 0
    porcbrancos = 0



print("Candidato 1:", ctcand1)
print("Candidato 2:", ctcand2)
print("Candidato 3:", ctcand3)
print("Votos nulos:", nulos)
print("Votos em branco:", brancos)
print("Percentual nulos:",porcnulos)
print("Percentual brancos: ",porcbrancos)