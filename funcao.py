'''
As funções são como pequenos blocos de código que podemos reaproveitar como quisermos.
Ajudam a economizar tempo, reduzem a repetição desnecessária de código,
e facilitam na manutenção e organização do código.

def refeicao(prato_principal, acompanhamento, bebida):
    return f"Olá! Está aqui o seu pedido de {prato_principal}, {acompanhamento} e {bebida}. Bom apetite!"


pedido = refeicao('hamburguer', 'batatas fritas', 'refrigerante de laranja')

print(pedido)

A criação de uma função em Python sempre segue uma mesma “receita”.
Sendo assim, sempre criamos as funções em Python com a palavra-chave def,
seguida do nome da função, e os parâmetros entre parênteses () e, no final, dois-pontos.
Veja a sintaxe geral de uma função:

def nomedafuncao(param1, param2, ...):

    (...)

    return resultado


def calcular_area_triagulo (base, altura):
    area = (base * altura) / 2
    return area

print(calcular_area_triagulo(8, 12))
print(f'A área do triângulo é: {calcular_area_triagulo(19, 10)}')
print(f'A área do triângulo é: {calcular_area_triagulo(20, 14)}')
'''

'''
def quadrado(numero):
    resultado = numero ** 2
    return resultado


for i in range(21):
    print(f"{i} * {i} = {quadrado(i)}")
'''


