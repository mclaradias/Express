import os

def exibir_nome_do_programa():
    print('Sabor Express\n')

def exibir_opcoes():
    print('01. Cadastrar restaurante')
    print('02. Listar restaurante')
    print('03. Ativar restaurante')
    print('04. Sair\n')

def finalizar_app():
    os.system('clear')
    print('Encerrando o programa\n')

def escolher_opcao():
    opcao_escolhida = int(input('Escolha uma opção: '))
    # print(type(opcao_escolhida))

    if opcao_escolhida == 1:
        print('Cadastrar restaurante')
    elif opcao_escolhida == 2:
        print('Listar restaurante')
    elif opcao_escolhida == 3:
        print('Ativar restaurante')
    else: 
        finalizar_app()

def main():
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()