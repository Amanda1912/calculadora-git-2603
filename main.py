numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o primeiro número: "))

print("Escolha a operação")
print("1. Soma")
print("2. Subtração")
print("3. Multiplicação")
print("4. Divisão")

operaçao = input("Digite o número da operação desejada: ")

if operaçao == "1":
    resultado = numero1 + numero2
    print(f"O resultado da soma é: {resultado}")
elif operaçao == "2":
    resultado = numero1 - numero2
    print(f"O resultado da subtração é: {resultado}")
elif operaçao == "3":
    resultado = numero1 * numero2
    print(f"O resultado da multiplicação é: {resultado}")
elif operaçao == "4":
    resultado = numero1 / numero2
    print(f"O resultado da divisão é: {resultado}")
else:
    print("Operação inválida")
