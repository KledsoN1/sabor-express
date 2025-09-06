import os

restaurantes = [{'Nome': 'Praça', 'Categoria': 'Japonesa', 'Ativo': False},
                {'Nome': 'Pizza Suprema', 'Categoria': 'Pizza', 'Ativo': True},

                {'Nome': 'Cantina', 'Categoria': 'Italiano', 'Ativo': False}]

def exibir__nome__do__programa(): 
    print('''
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░ 
      ''')

def exibir_opcoes():    
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Alternar estado do restaurante')
    print('4. Sair\n')

def finalizar_app():
   exibir_subtitulo('FInalizando o App')

def voltar_ao_menu():
    input('\nDigite uma tecla para voltar ao menu principal')
    main()


def opcao_invalida():
    print('Opção inválida!\n')
    voltar_ao_menu()

def exibir_subtitulo(texto):
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
   
    print()

def cadastrar_novo_restaurante():
    '''Função responsável pelo cadastro de um novo restaurante

    Inputs: Recebe nome do novo restaurante,
            Recebe a categoria do novo restaurante,

    Outputs: 
            Adiciona os dados do restaunte a lista de restaurantes                
    
    '''
    exibir_subtitulo('Cadastrar novo restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadatrar: ')
    categoria = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'Nome':nome_do_restaurante, 'Categoria': categoria, 'Ativo':False}
    restaurantes.append(dados_do_restaurante)
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso')
    voltar_ao_menu()



def listar_restaurantes():
    exibir_subtitulo('Listando os restaurantes')

    print(f'{"Nome do restaurante".ljust(23)}|{"Categoria".ljust(24)}|Status')
    for restaurante in restaurantes:
        nome_do_restaurante = restaurante['Nome']
        categoria = restaurante['Categoria']
        ativo = 'ativo' if restaurante['Ativo'] else 'desativado'
        print(f'{nome_do_restaurante.ljust(20)}   | {categoria.ljust(20)}   | {ativo}')

    voltar_ao_menu()

def alternar_estado_restaurante():
    exibir_subtitulo('Alterando estado do restaurante')
    nome_restaunte = input('Digite o nome do restaurante que deseja alterar o estado')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaunte == restaurante['Nome']:
            restaurante_encontrado = True
            restaurante['Ativo'] = not restaurante['Ativo']
            mensagem = f'O restaurante {nome_restaunte} foi ativado com sucesso' if restaurante['Ativo'] else f'O restaurante {nome_restaunte} foi desativado com sucesso'
            print(mensagem)

    if not restaurante_encontrado:
        print('Restaurante não encontrado')         

    voltar_ao_menu()


def escolher_opcao():
    try:
        opcao_escolhida = int(input('Selecione uma opção: '))

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()

        elif opcao_escolhida == 2:
            listar_restaurantes()

        elif opcao_escolhida == 3:
           alternar_estado_restaurante()

        elif opcao_escolhida == 4:
            finalizar_app()
        else: 
            opcao_invalida()
    except:
        opcao_invalida()
            


def main():
    os.system('cls')
    exibir__nome__do__programa()
    exibir_opcoes()
    escolher_opcao()


if __name__ == '__main__':
    main()








    
