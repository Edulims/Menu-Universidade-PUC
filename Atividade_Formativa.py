# listas
menu_principal = ['Estudante', 'Disciplinas', 'Professores', 'Turmas', 'Matriculas', 'Sair']
segundo_menu = ['Incluir', 'Listar', 'Atualizar', 'Excluir', 'Voltar ao menu principal']
estudante = []
disciplinas = ['Ética', 'Introdução à Filosofia', 'Raciocínio Computacional']
professores = ['KARINA INÊS PALUDO', 'HUGO ALLAN MATOS', 'WELLINGTON RODRIGO MONTEIRO']
turmas = ['Inverno']
matriculas = ['ADS225']

# Primeiro Menu
while True:
    print(f'\nBem vindo, escolha o número da opção desejada abaixo')
    print()

    print(f'{"Menu Principal":-^30}')

    print(f'{"1. Estudante":^30}')
    print(f'{'2. Disciplinas':^32}')
    print(f'{'3. Professores':^32}')
    print(f'{'4. Turmas':^28}')
    print(f'{'5. Matrículas':^32}')
    print(f'{'6. Sair':^25}\n')
    escolha = int(input(f'escolha o número da opção desejada: '))

    if escolha == 1:
        print(f'\nVocê escolheu a opção {escolha} - {menu_principal[escolha - 1]}\n')

        # Definir qual lista
        if escolha == 1:
            lista_atual = estudante
        elif escolha == 2:
            lista_atual = disciplinas
        elif escolha == 3:
            lista_atual = professores
        elif escolha == 4:
            lista_atual = turmas
        elif escolha == 5:
            lista_atual = matriculas

        # Segundo Menu
        while True:
            print(f'{"Segundo Menu":-^30}')
            print(f'1. Incluir')
            print(f'2. Listar')
            print(f'3. Atualizar')
            print(f'4. Excluir')
            print(f'5. Voltar ao menu principal\n')
            escolha_2 = int(input('Escolha o número da opção desejada do segundo menu: '))
            print(f'Você escolheu a opção {escolha_2} - {segundo_menu[escolha_2 - 1]}\n')

            if escolha_2 == 1:  # Incluir
                item = input(f'Na categoria {menu_principal[escolha - 1]} o que deseja adicionar: ')
                lista_atual.append(item)
                print(f'{item} adicionado com sucesso!\n')

            elif escolha_2 == 2:  # Listar
                if lista_atual:
                    print(f'\nItens cadastrados em {menu_principal[escolha_2 - 1]}:')
                    for i, item in enumerate(lista_atual, 1):
                        print(i, '-', item, '\n')
                else:
                    print(f'Nenhum item encontrado em {segundo_menu[escolha_2 - 1]}.\n')

            elif 3 <= escolha_2 <= 4:  # Atualizar e Excluir
                print('EM DESENVOLVIMENTO!\n')

            elif escolha_2 == 5:  # Voltar
                print('Voltando ao menu principal...')
                break

            else:
                print('Opção inválida, tente novamente.')

    elif 2 <= escolha <= 5:
        print(f'\nVocê escolheu a opção {escolha} - {menu_principal[escolha - 1]}')
        print('EM DESENVOLVIMENTO!\n')

    else:
        print('SAINDO DO PROGRAMA!\n')
        break







