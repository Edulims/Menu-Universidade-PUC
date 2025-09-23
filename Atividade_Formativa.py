# listas
menu_principal = ['Estudante', 'Disciplinas', 'Professores', 'Turmas', 'Matriculas', 'Sair']
segundo_menu = ['Incluir', 'Listar', 'Atualizar', 'Excluir', 'Voltar ao menu principal']
lista_estudantes = []
dados_estudante = {}
disciplinas = ['Ética', 'Introdução à Filosofia', 'Raciocínio Computacional']
professores = ['KARINA INÊS PALUDO', 'HUGO ALLAN MATOS', 'WELLINGTON RODRIGO MONTEIRO']
turmas = ['Inverno']
matriculas = ['ADS225']

# função
def menu_principal_funcao ():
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
    return escolha


def segundo_menu_funcao ():
    print(f'{"Segundo Menu":-^30}')
    print(f'1. Incluir')
    print(f'2. Listar')
    print(f'3. Atualizar')
    print(f'4. Excluir')
    print(f'5. Voltar ao menu principal\n')
    escolha_2 = int(input('Escolha o número da opção desejada do segundo menu: '))
    return escolha_2


def incluir_estudante ():
    for i in range(3):
        codigo = int(input('Digite o código de estudante: '))
        nome = input('Digite o nome do estudante: ')
        cpf = input('Digite o cpf do estudante: ')

        dados_estudante = {
            'cod_estudante': codigo,
            'nome_estudante': nome,
            'cpf_estudante': cpf,
        }
        lista_estudantes.append(dados_estudante)
        print(f'Estudante {nome} adicionado com sucesso!')
        break


def listar_estudantes ():
    for estudante in lista_estudantes:
        print(estudante)
    else:
        print('Nenhum estudante cadastrado!')


def editar_estudante ():
    if not lista_estudantes:
        print('Nenhum estudante cadastrado!')
    else:
        codigo_editar = int(input('Informe o código de estudante que deseja editar: '))
        estudante_encontrado = None

        for dados_estudante in lista_estudantes:  # Buscar em cada dicionario dentro da lista
            if dados_estudante[
                'cod_estudante'] == codigo_editar:  # Se o codigo que informei é igual ao codigo dos dicionários
                estudante_encontrado = dados_estudante  # atribuir o dicionario encontrado para a variável
                break

        if estudante_encontrado:  # True, estudante encontrado é igual ao dicionario atribuído
            estudante_encontrado['cod_estudante'] = int(input('Digite o novo código de estudante: '))  # novos valores
            estudante_encontrado['nome_estudante'] = input('Digite o novo nome do estudante: ')  # novos valores
            estudante_encontrado['cpf_estudante'] = input('Digite o cpf do estudante: \n')  # novos valores
            print(f'Estudante {estudante_encontrado['nome_estudante']} alterado com sucesso!\n')

        else:
            print(f'Código {codigo_editar} de estudante não encontrado!')


def excluir_estudante ():
    if not lista_estudantes:  # Validar se a lista não esta vazia
        print('Nenhum estudante cadastrado!')
    else:
        estudante_removido = None
        codigo_para_excluir = int(input('Informe o código do estudante que deseja excluir: '))

        for dados_estudante in lista_estudantes:  # buscar em cada dicionario dentro da lista
            if dados_estudante[
                'cod_estudante'] == codigo_para_excluir:  # Se o codigo que informei é igual ao codigo dos dicionários
                confirmacao = input(f'Codigo {codigo_para_excluir} encontrado, deseja realmente excluir (s/n) ? ')
                if confirmacao == 's':
                    estudante_removido = dados_estudante  # atribuir o dicionario encontrado para a variável
                    print(f'Estudante removido com sucesso!')
                    break

        else:
            print(f'Código {codigo_para_excluir} não encontrado!')

        lista_estudantes.remove(estudante_removido)  # deletar na lista o dicionario = estudante_removido


# Primeiro Menu
while True:
    escolha = menu_principal_funcao ()

    match escolha:
        case 1:
            print(f'\nVocê escolheu a opção {escolha} - {menu_principal[escolha - 1]}\n')

            # Segundo Menu
            while True:
                escolha_2 = segundo_menu_funcao()
                print(f'Você escolheu a opção {escolha_2} - {segundo_menu[escolha_2 - 1]}\n')
                match escolha_2:
                    case 1:  # Incluir
                        incluir_estudante()

                    case 2:  # Listar
                        listar_estudantes()

                    case 3: # Editar
                        editar_estudante()

                    case 4: # Excluir
                        excluir_estudante()

                    case _:
                        print('Voltando para o --- Menu Principal! ---')
                        break

        case 2 | 3 | 4 | 5:
            print('EM DESENVOLVIMENTO!')

        case _:
            print('SAINDO DO PROGRAMA!\n')
            break