'''
Tuplas
tupla, os elementos são armazenados em uma estrutura imutável, ou seja, uma vez criada, a tupla não pode ser alterada.

Por essa razão, as tuplas são mais adequadas quando se deseja armazenar elementos que não precisam ser modificados,
como as coordenadas de um ponto em um plano cartesiano ou os valores de uma data (dia, mês e ano).
Já as listas são mais flexíveis e mais indicadas quando se deseja armazenar uma coleção de elementos que podem
ser alterados ao longo do tempo.
'''

'''
pessoas = ("João", "Maria", "José")  # tuplas são criadas com ().
elementos = ("banana", 5, True, 3.14)
'''

'''
coordenadas = (40.7128, -74.0060)
dias_da_semana = ("segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo")
pontuacao_jogo = (1200, 3)
'''

'''
animais = ("gato", "cachorro", "papagaio", "peixe")

for animal in animais:
    print(animal)
'''

'''
carros = ('fusca', 'fiesta', 'oggi', 'uno')

if 'fusca' in carros:
    print('Fusca está na lista')
else:
    print('Fusca não está na lista')
'''

'''
Adicionando e removendo elementos
Olha, como as tuplas são imutáveis, não dá para adicionar ou remover elementos depois que ela foi criada. Dito isso, temos uma alternativa: colocar as alterações que queremos em uma tupla dentro de uma nova tupla. Por exemplo:

Para adicionar um novo item ao dicionário, podemos simplesmente atribuir um valor a uma nova chave, como por exemplo:

tupla1 = (1, 2, 3)
tupla2 = tupla1 + (4,)
print(tupla2)  # saída: (1, 2, 3, 4)
'''
'''
# para remover em tupla
tupla1 = (10, 20, 30, 40, 50)
tupla2 = (tupla1[0], tupla1[2], tupla1[4])
print(tupla2)  # saída: (10, 30, 50)
'''

'''
numeros = (5, 1, 3, 2, 4)
numeros_ordenados = tuple(sorted(numeros))
print(numeros_ordenados) # saída: (1, 2, 3, 4, 5)
'''

'''
numeros = (5, 1, 3, 2, 4)
numeros_ordenados = tuple(sorted(numeros))
print(numeros_ordenados) # saída: (1, 2, 3, 4, 5)

Aqui, ordenamos uma tupla chamada numeros com o uso da função sorted(), 
que já vimos antes. Só que temos um problema: 
o resultado dessa sorted() não retorna uma tupla, mas sim uma lista. 
Então, usamos a função tuple() para converter uma lista em tuplas. Epa, pera:

🆕 Podemos converter listas para tuplas usando a função tuple(). 
Da mesma forma, podemos converter tuplas em listas usando a função list(). 
Funciona de um jeito bem parecido com a forma que usamos as funções 
string(), int() e float() para fazermos outras conversões com variáveis, sabe?

Também podemos usar a mesma lógica com tuplas que contenham strings. 
Veja só:

nomes = ("Ana", "Carlos", "Beatriz", "Daniel")
nomes_ordenados = tuple(sorted(nomes))
print(nomes_ordenados) # saída: ('Ana', 'Beatriz', 'Carlos', 'Daniel')
Aqui, o funcionamento é igual: temos uma tupla chamada nomes e que possui uma lista de strings que não está ordenada alfabeticamente. Então, usamos a sorted() para ordenar. O resultado da sorted() é uma lista ordenada alfabeticamente. Para converter esta lista de volta em tupla utilizamos o tuple().
'''

'''
tupla = ('a', 'b', 'c', 'd', 'e')
elemento = tupla[2]
print(elemento)  # saída: 'c'
'''

'''
tupla = ('a', 'b', 'c', 'd', 'e')
subtupla = tupla[1:4]
print(subtupla)  # saída: ('b', 'c', 'd')
'''

'''
tupla = ('a', 'b', 'c', 'd', 'e')
ultimo_elemento = tupla[-1]
print(ultimo_elemento)  # saída: 'e'
'''
cadatro_pessoa = ('Wellington', 'PUCPR', 'Doutorado', 'Tomate', 'Nossa')
cadastro_outra_pessoa = ('Eduardo', 'PUCPR', 'Graduação', 'Abacate', 'Nossa')

cadastro_pessoa_como_dicionario = {
    'primeiro_nome': 'Wellington',
    'alma_master': 'PUCPR',
    'grau_instrucao': 'Doutorado',
    'fruta_favorita': 'Tomate',
    'turma_favorita': 'Nossa',
    'anos_experiencia': 12.5,
}


'''
lista_de_tuplas = []
lista_de_tuplas.append(cadatro_pessoa)
lista_de_tuplas.append(cadastro_outra_pessoa)

lista_de_dicionario = []
lista_de_dicionario.append(cadastro_pessoa_como_dicionario)

for elemento in lista_de_dicionario:
    for campo in elemento:
        print(f'{campo}: {elemento[campo]}')
'''

'''
# Dicionários, para criar se usa o {}, primeiro a chave: valor
apartamentos = {
    100: 'Ana',
    101: 'Roberto',
    102: 'Rita',
    103: 'Eduardo'
}

meu_dicionario_vazio = {}  # dicionário vazio

pessoa = {
    'nome': 'João',
    'idade': 30,
    'cidade': 'São Paulo'
}

# percorrendo as chaves do dicionário
for chave in pessoa:
    print(chave)
print()

for chave in pessoa.keys():
    print(chave)
print()

# percorrendo os valores do dicionário
for chave in pessoa.values():
    print(chave)
print()

for chave in pessoa:
    print(pessoa[chave]) # No meu dicionário pessoa, quero o valor da [chave]
print()

# percorrendo as chaves e valores do dicionário ao mesmo tempo
for chave, valor in pessoa.items():
    print(f'{chave}:  {valor}')
'''

'''
# criação de um dicionário com algumas informações
estoque = {
    'banana': 10,
    'maça': 5,
    'laranja': 8
}

# percorrendo as chaves e valores do dicionário e exibindo info sobre o estoque
for chave, valor in estoque.items():
    print(f'Temos {valor} unidade de {chave} em estoque.') 
print()

for chave in estoque.keys(): # No dicionário estoque, quero o valor da chave, estoque[chave]
    print(f'Temos {estoque[chave]} unidade de {chave} em estoque.') # estoque[banana], estoque[maça]
'''

'''
# Adicionar elemento
pessoa = {
    'nome': 'João',
    'idade': 30,
    'cidade': 'São Paulo'
}

pessoa['profissão'] = 'engenheiro'
print(pessoa)

# Removendo elementos
meu_dicionario = {
    'a': 1,
    'b': 2,
    'c': 3,
}

del meu_dicionario['b']
print(meu_dicionario)

# Eliminar elemento do dicionário mas salvar o valor em uma variável
meu_dicionario_2 = {
    'a': 1,
    'b': 2,
    'c': 3,
}

valor = meu_dicionario_2.pop('b')
print(meu_dicionario_2)
print(valor)
'''

'''
Agora, vou ficar devendo esta parte. Um dicionário em Python 
é uma estrutura de dados que não é ordenada. 
Dito isso, dá para ordenarmos as chaves ou os valores de forma separada. 
Veja só:

dicionario = {"c": 3, "a": 1, "d": 4, "b": 2}
chaves_ordenadas = sorted(dicionario.keys())
print(chaves_ordenadas) # imprime ['a', 'b', 'c', 'd']

dicionario = {"c": 3, "a": 1, "d": 4, "b": 2}
valores_ordenados = sorted(dicionario.values())
print(valores_ordenados) # imprime [1, 2, 3, 4]

isto não significa que o nosso dicionário foi ordenado: 
apenas criamos uma lista separada contendo as chaves ordenadas. 
'''

'''
# Acessando elemento
# Definindo um dicionário
pessoa = {
    "nome": "João",
    "idade": 30,
    "cidade": "São Paulo"
}

# Acessando um valor através da chave
print(pessoa["nome"]) # Saída: "João"

# Acessando um valor com o metodo get()
pessoa_2 = {
    'nome': 'Eduardo',
    'idade': 31,
    'cidade': 'Curitiba'
}

print(pessoa_2.get('nome'))
print(pessoa_2.get('idade'))
print(pessoa_2.get('cidade'))
'''

'''
# Modificando elementos
pessoa = {
    "nome": "João",
    "idade": 25,
    "cidade": "São Paulo"
}

pessoa['idade'] = 31
print(pessoa)

# criação do dicionário
estoque = {
    "laranja": 10,
    "maçã": 15,
    "banana": 20
}

# modificando um elemento
estoque["banana"] = 30

# impressão do dicionário após a modificação
print(estoque)
'''

'''
agenda = {"Maria": "(41) 98765-4321", "João": "(11) 12345-6789", "Rosana": "(21) 91827-3645"}
print(agenda)
# adiciona um novo elemento no vetor
agenda["José"] = "(19) 98877-1122"
print(agenda)
# cria um dicionário com chaves e valores específicos
chaves = ["chave1", "chave2", "chave3"]
valores = "valor"
novo_dicionario = dict.fromkeys(chaves, valores)
print(novo_dicionario)
# mostra a lista de itens do dicionário
print(agenda.items())
# mostra a lista de chaves do dicionário
print(agenda.keys())
# mostra a lista de valores do dicionário
print(agenda.values())
# remove um item de chave específica
agenda.pop("Maria")
print(agenda)
# remove o último item inserido
agenda.popitem()
print(agenda)
# retorna ou insere o valor de uma chave em específico
print(agenda.setdefault("Rosana", "(21) 91827-3645"))
print(agenda.setdefault("Maria", "(41) 98765-4321"))
print(agenda)
# adiciona o conteúdo de um dicionário a outro
agenda.update(novo_dicionario)
print(agenda)
# limpa o conteúdo de um dicionário
agenda.clear()
print(agenda)
'''

'''
Dicionário – métodos 
Método	Descrição
clear()	Remove todos os elementos de um dicionário.
copy()	Retorna a cópia de um dicionário.
fromkeys()	Retorna um dicionário com chaves e valores específicos.
get()	Retorna o valor de uma chave específica.
items()	Retorna uma lista contendo uma tupla para cada par chave-valor.
keys()	Retorna uma lista contendo as chaves de um dicionário.
pop()	Remove um elemento de uma chave específica.
popitem()	Remove o último elemento inserido no dicionário.
setdefault()	Retorna o valor de uma chave específica. Caso não exista, insere esse valor.
update()	Adiciona um conjunto de pares chave-valor a um dicionário.
values()	Retorna a lista de valores de um dicionário.
'''

'''
agenda = {} # dicionario vazio
print('*** Cadastro de telefones ***')
while True:
    contato = input('Digite o nome do contato: ')
    telefone = input('Digite o telefone do contato: ')
    if len(contato) < 3:
        print('O nome do contato deve ter no minimo 3 caracteres.')
        continue
    if len(telefone) < 10:
        print('O telefone deve ter no minimo 10 caracteres.')
        continue
    if contato in agenda:
        if input(f'Contato já cadastrado com o número {agenda[contato]}. Deseja alterar? [s/n]: ') == 'n':
            continue
    if telefone in agenda.values():
        print('Telefone já cadastrado para outro contato')
        continue
    agenda[contato] = telefone
    if input('Deseja cadastrar um novo contato (s/n): ') == 'n':
        break

print(agenda)
'''






















