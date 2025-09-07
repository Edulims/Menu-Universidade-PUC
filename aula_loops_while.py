'''
while True:
    numero_correto = 5
    numero = int(input("Advinhe um número entre 1 e 10: "))

    if numero == numero_correto:
        print('Parabéns, você acertou')
        break
    else:
        print('Errou, tente novamente.')
'''

'''
limite = 50
soma = 0

while soma <= limite:
    valor = int(input('Digite um número: '))
    soma += valor
    print(f'A soma até agora deu {soma}')
'''

'''
print('Testando o for:\n')
soma = 0
for elemento in range(10):
    soma += elemento
    print(soma)

print('\n\nTestando o while True:\n')
soma = 0
elemento = 0
while True:
    soma += elemento  # soma = soma + elemento
    elemento += 1  # elemento = elemento + 1
    print(soma)

    if elemento == 10:
        break

print('\n\nTestando o while:\n')
soma = 0
elemento = 0
while elemento < 10:
    soma += elemento  # soma = soma + elemento
    elemento += 1  # elemento = elemento + 1
    print(soma)

    if elemento == 10:
        break
'''

'''
nome = input("Por favor, digite o seu nome: ")
for i in nome:
    print(i)
'''
'''
soma = 0
for i in range(3):
    num = int(input("Digite o " + str(i + 1) + " número: ")) # o i começa em 0 = 0 + 1
    soma += num
print("A soma dos números é", soma)
'''
'''
fatorial = 1
expressao = "Expressão: "
num = int(input("Digite um número para o cálculo do fatorial: "))
for i in range(num, 0, -1):
    fatorial *= i
    expressao += str(i)
    if i > 1:
        expressao += " * "
print("O valor do fatorial de", num, "é", fatorial, expressao)
'''

'''
soma = 0
for i in range(10):
    num = int(input("Digite o " + str(i + 1) + " número: "))
    if num == 0:
        break
    soma += num
print("A soma dos números é", soma)
'''

'''
soma = 0
num = -1
while num != 0:
    num = int(input("Digite um número para somar (0 finaliza): "))
    soma += num
print("A soma dos números é ", soma)
'''

'''
soma = 0
num = -1
while True:
    num = int(input("Digite um número para somar (0 finaliza): "))
    if num == 0:
        break;
    soma += num
print("A soma dos números é ", soma)
'''

'''
try:
    num = int(input("Digite um número: "))
except:
    print("Valor inválido")
'''

'''
while True:
    try:
        num = int(input("Digite um número: "))
        break
    except ValueError:
        print("Valor inválido")
print("Número validado:", num)
'''


'''
#  Exemplo de aplicação 9: Elabore um programa que solicite um número inteiro ao usuário, em um intervalo entre 1 e 5.

while True:
    try:
        num = int(input("Digite um número inteiro entre 1 e 5: "))
        if 1 <= num <= 5:
            break
        else:
            print("O número deve estar entre 1 e 5.")
    except ValueError:
        print("Valor inválido")
print("Número validado:", num)
'''

'''
cont_par = 0
cont_impar = 0

for i in range(10):
    if i % 2 == 0:
        cont_par += 1
    else:
        cont_impar += 1
print(f'Dos 10 números informados, {cont_par} são números pares.\n'
      f'Dos 10 números informados, {cont_impar} são números impares.')
'''

'''
maior = -1000000
menor = 1000000
for i in range(5):
    num = int(input('Digite um número: '))
    if num < menor:
        menor = num
    if num > maior:
        maior = num
print(f'O menor é: {menor} e o maior é: {maior}')
'''

'''
frase = input("Digite um texto qualquer:")
consoantes = ""
for letra in frase:
    if letra.lower() not in "aeiou":
        consoantes = consoantes + letra

print(consoantes)
'''

'''
num = int(input('Digite um numero para fazer a tabuada até 10: '))

for i in range(1, 11):
    print(f'{num} X {i} = {num * i}')
'''

'''
num_inicial = int(input('Digite um numero inicial: '))
num_final = int(input('Digite um numero final: '))

for i in range(num_inicial, num_final + 1):
    if i % 2 == 0:
        print(f'{i} é um número par')
'''

'''
num = int(input('Digite um numero: '))
primo = True

for i in range(2, num):
    if num % i == 0:
        primo = False
        break

if primo == True:
    print(f'{num} é primo')
else:
    print(f'{num} não é primo')
'''

'''
num = int(input('Digite um numero: '))
fatorial = 1

for i in range(1, num+1):
    fatorial *= i

print(f'O fatorial de {num} = {fatorial}')
'''
