'''varios_nomes = ['edu', 'junior', 'senior']
varios_numeros = [1, 2, 3, 1.50, 7.5]
varios_booleans = ['True', 'False']
nova_lista = []

print(varios_nomes)
for i in varios_nomes:
    print(i)
print()

varios_nomes.append('Novo nome A')
varios_nomes.append('Novo nome B')
varios_nomes.append('Novo nome C')

print(varios_nomes)
for i in varios_nomes:
    print(i)
'''

'''
nums = []
for i in range (10):
    num = int(input('Digite um valor: '))
    nums.append(num)
print(nums)
'''

'''
pares = []
impares = []
for i in range (5):
    num = int(input('Digite um valor: '))
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)
print(f'Os números pares {pares} e impares {impares}')
'''

'''
nums = [1, 4, 23, 11, 8]
for i in nums:
    print(i)
'''

'''
nums = [17, 33, 23, 11, 8, 15, 9]
maior = nums[0]
menor = nums[0]
for num in nums:
    if num > maior:
        maior = num
    if num < menor:
        menor = num
print("O maior número da lista é", maior, "e o menor é", menor)
'''

'''
nums = [17, 33, 23, 11, 8, 15, 9]
aux = 0
for _ in range(len(nums) - 1):
    for i in range(len(nums) - 1):
        if nums[i] > nums[i+1]:
            aux = nums[i]
            nums[i] = nums[i+1]
            nums[i+1] = aux
print(nums)
'''

'''
coordenadas = []
for i in range(3):
    x = int(input("Insira um valor de x: "))
    y = int(input("Insira um valor de y: "))
    coordenadas.append([x, y])
print(coordenadas)
'''
'''
nomes = []
while True:
    nome = input("Digite o nome: ")
    if nome == "sair":
        break
    sobrenome = input("Digite o sobrenome: ")
    nome_completo = [nome, sobrenome]
    nomes.append(nome_completo)

for nome in nomes:
    print(nome[1] + ", " + nome[0])
'''

'''
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(m[1][1])      # pega a segunda lista [1] e depois segunda posição [1] = 5
'''

'''
numero = [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
positivo_par = []
negativo_impar = []


for i, item in enumerate(numero):
    if item > 0 and item % 2 == 0:
        positivo_par.append([i, item])
    if item < 0 and item % 2 != 0:
        negativo_impar.append([i, item])

print(f'Números positivos e pares são: ')
for i in positivo_par:
    print(i)
print(f'Números negativos e impar são: ')
for i in negativo_impar:
    print(i)
'''

'''
positivo_par = []
negativo_impar = []

for i, item in enumerate(range(-10, 11)):
    if item > 0 and item % 2 == 0:
        positivo_par.append([i, item])
    if item < 0 and item % 2 != 0:
        negativo_impar.append([i, item])

print(f'Números positivos e pares são: ')
for i in positivo_par:
    print(i)
print(f'Números negativos e impar são: ')
for i in negativo_impar:
    print(i)
'''

'''
lista_vazia = []
print(lista_vazia)

lista_vazia.append(10)
lista_vazia.append(20)
lista_vazia.append(30)
print(lista_vazia)
'''

'''
nums = [17, 33, 23, 11, 8, 15, 9]

nums.sort(reverse=True)
print(nums)
'''