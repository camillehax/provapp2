
ct=0
soma=0
menor=0
maior=0
maior50=0
print("Digite [0] para sair da repetição")
valor = float(input("Digite um valor:"))
if valor == 0:
    print("Nenhum valor foi digitado")
else:
    maior = valor
    menor = valor
    ct += 1
    soma += valor
    if valor >= 50:
        maior50 += 1
    while True:
        valor = float(input("Digite um valor: "))
        if valor == 0:
            break
        ct += 1
        soma += valor
        if valor > maior:
            maior = valor
        if valor < menor:
            menor = valor
        if valor >= 50:
            maior50 += 1

print("A quantidade de valores digitados foi: ", ct)
print("A soma dos valores digitados: ",soma)
print("A média dos números digitados é: ",soma/ct)
print("Maior valor= ",maior)
print("Menor valor= ",menor)
print("A quantidade de valores maior que 50 digitados foi: ", maior50)


