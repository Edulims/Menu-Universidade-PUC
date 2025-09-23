grimorio_magias = {
    1: "Chuva de fogo",
    2: "Lança de gelo",
    3: "Bola de fogo"
}

# Definição das funções para cada magia
def invocar_chuva_fogo():
    print("""Você usou Chuva de Fogo.
    Começa a cair uma chuva de bolas de fogo, 2d6 + int de dano""")

def lanca_gelo():
    print("""Você usa Lança de Gelo.
    O gelo de suas mãos vira uma lança curta e você arremessa contra o inimigo, 1d6 + int de dano""")

def bola_fogo():
    print("""Você usa Bola de Fogo.
    Sua mão queima e surge uma bola de fogo, você lança contra o inimigo, 1d6 de dano""")

print("Você está batalhando contra um Orc, escolha o seu ataque:\n")

# Loop do jogo
while True:
    print(f"""
Sua lista de magias atuais:
    1. {grimorio_magias[1]}
    2. {grimorio_magias[2]}
    3. {grimorio_magias[3]}
""")

    escolha = input("""Mago, grite o nome da magia que deseja lançar
(por gentileza, escreva o nome correto da magia, não grite de verdade):
""")

    match escolha:
        case "Chuva de fogo":
            invocar_chuva_fogo()
            break
        case "Lança de gelo":
            lanca_gelo()
            break
        case "Bola de fogo":
            bola_fogo()
            break
        case _:
            print("""
Mago, suas palavras não foram claras e a magia falhou.
Letras maiúsculas e minúsculas fazem a diferença. Tente novamente.
""")