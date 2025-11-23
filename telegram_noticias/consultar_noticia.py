
import Banco_De_Dados
import os
import textwrap

def limpar_tela():

    os.system('cls' if os.name == 'nt' else 'clear')

def formatar_e_exibir_noticias(lista_de_noticias):
    """
    Recebe uma lista de notícias e a exibe de forma organizada e legível no terminal.
    """
    if not lista_de_noticias:
        print("\nNenhuma notícia encontrada para esta consulta.")
        return

    print("\n--- RESULTADOS ENCONTRADOS ---\n")
    for i, noticia in enumerate(lista_de_noticias, 1):
        # Imprime o cabeçalho de cada notícia
        print(f"Notícia {i} de {len(lista_de_noticias)}")
        if 'data_email' in noticia:
            print(f"Data: {noticia['data_email']}")
        print(f"Título: {noticia['titulo']}")
        print("-" * 30)
        
        
        corpo_formatado = textwrap.fill(noticia['corpo'], width=80)
        print(corpo_formatado)
        
        print("\n" + "=" * 50 + "\n")

def exibir_menu():
    """Exibe o menu principal de opções para o usuário."""
    print("\n*** Central de Notícias Daily Fin ***")
    print("1. Buscar notícias por data")
    print("2. Buscar notícias por palavra-chave")
    print("3. Ver as últimas notícias salvas")
    print("0. Sair")

def main():
    """Função principal que executa o loop do menu."""
    while True:
        exibir_menu()
        escolha = input("Digite o número da sua escolha: ")

        limpar_tela()

        if escolha == '1':
            data = input("Digite a data no formato AAAA-MM-DD: ")
            noticias = Banco_De_Dados.buscar_noticias_por_data(data)
            formatar_e_exibir_noticias(noticias)

        elif escolha == '2':
            palavra = input("Digite a palavra-chave para buscar: ")
            noticias = Banco_De_Dados.buscar_noticias_por_palavra_chave(palavra)
            formatar_e_exibir_noticias(noticias)

        elif escolha == '3':
            print("Buscando as notícias mais recentes...")
            noticias = Banco_De_Dados.buscar_ultimas_noticias()
            formatar_e_exibir_noticias(noticias)

        elif escolha == '0':
            print("Saindo do programa. Até mais!")
            break
        
        else:
            print("Opção inválida. Por favor, tente novamente.")
        
        
        input("\nPressione Enter para continuar...")
        limpar_tela()


if __name__ == "__main__":
    main()