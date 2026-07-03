playlist = []

# print("Mostrar playlist" , playlist)

# for musica in playlist:
#     print(musica)

while True:
    print("\n" + "=" * 30)
    print(" " * 6, "MENU PLAYLIST", " " * 4)
    print("=" * 30)
    print("1. Adicionar música")
    print("2. Ver playlist")
    print("3. Alterar música por posição")
    print("4. Remover música por nome")
    print("5. Sair do programa ")
    print("=" * 30)
    
    # entrada da opção do usuario

    opcao = input("Escolha uma opção de (1-5)")
    print("=" * 30)

    # --- Opção 1: ADICIONAR ---
    if opcao == "1":
        nova_musica = input("Digite o nome da música para adicionar: ")
        playlist.append(nova_musica)
        print(f"'{nova_musica}' foi adicionada com sucesso!")

    elif opcao == "2":
        if len(playlist) == 0:
            print("Sua playlist está vazia no momento!")
        else:
            print("--- SUA PLAYLIST ---")
            for indice, musica in enumerate(playlist):
                print(f"Posição {indice} -> {musica}")

    # Opção 3: Alterar
    elif opcao == "3":
        if len(playlist) == 0:
            print("Não há mpusicas para alterar. A playlist está vazia!")
        else:
            posicao = int(input("Digite o nome da música que deseja" \
            "alterar: "))

            if 0 <= posicao < len(playlist) :
                musica_antiga = playlist[posicao]
                nova_musica = input(f"Substituir '{musica_antiga}' por: ")
                playlist[posicao] = nova_musica
                print("Música alterada com sucesso!")

            else:
                print("Posição inválida! Verifique os números na opção 2.")

    # --- Opção 4: REMOVER ---
    elif opcao == "4":
        if len(playlist) == 0:
            print("Não há músicas para remover. Playlist vazia!")
        else:
            musica_remover = input("Digite o nome da música que deseja remover: ")

            if musica_remover in playlist:
                playlist.remove((musica_remover))
                print(f"{musica_remover} removida com sucesso!")

            else:
                print("Música não encontrada. Atenção com maiúsculas e minúsculas!")

    # --- OPÇÃO 5: SAIR ---

    elif opcao == "5":
        print("Encerrando o sistema de músicas, Até logo!")
        break
    else:
        print("Opção inválida! Escolha o número de 1 a 5")

