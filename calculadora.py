op = input("Escolha uma operação:(+, -, *, /): ")

if op == "+":
    n1 = float(input("Digite um número: "))
    n2 = float(input("Digite outro número: "))
    r = n1 + n2

elif op == "-":
    n1 = float(input("Digite um número: "))
    n2 = float(input("Digite outro número: "))
    r = n1 - n2 

elif op == "*":
    n1 = float(input("Digite um número: "))
    n2 = float(input("Digite outro número: "))
    r = n1 * n2

elif op == "/":
    n1 = float(input("Digite um número: "))
    n2 = float(input("Digite outro número: "))
    if n2 != 0 :
        r = n1 / n2
    else:
        r = "Erro: Divisão por zero não é permitida!"

else:
    r = "Operação inválida!"
print("Resultado:", r)