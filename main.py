print("Sistema de verificação de idade")
cont = 0
while cont < 4:
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    if idade < 0:
        print("Idade inválida.")
    elif idade >= 16:
        print(nome, "tem 16 anos ou mais.")
    else:
        print(nome, "tem menos de 16 anos.")
    cont += 1
print("Programa encerrado.")