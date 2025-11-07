v1 = int(input('Insira o primeiro valor: ')) 
op = (input('Qual operação: '))
v2 = int(input('Insira o segundo valor: '))

if op == "*":
    resultado = v1 * v2
    print(resultado)

elif op == "-":
    resultado = v1 - v2
    print(resultado)

elif op == "+":
    resultado = v1 + v2
    print(resultado)

elif op == "/":
    resultado = v1 / v2
    print(resultado)

else:
    print("!ERRO!... Operador invalido.")
