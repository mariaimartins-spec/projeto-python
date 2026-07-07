print("=" * 40)
print("      SISTEMA DE VERIFICAÇÃO DE IDADE")
print("=" * 40)
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
print()
if idade < 0:
    print("❌ Erro: a idade informada é inválida.")
else:
    print(f"Olá, {nome}!")
    if idade >= 18:
        print("✅ Você é maior de idade.")
    else:
        print("ℹ️ Você é menor de idade.")
print("\nObrigado por utilizar o sistema!")