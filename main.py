def linha():
    print("-" * 50)

def menu():
    print("""
📞 MENU DE OPÇÕES:
[1] Adicionar contato
[2] Listar contatos
[3] Remover contato
[4] Sair
""")

def main():
    contatos = []

    print("=" * 50)
    print("📱 SISTEMA DE LISTA DE CONTATOS")
    print("=" * 50)

    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = input("Digite o nome do contato: ").strip()
            telefone = input("Digite o telefone: ").strip()
            contato = {"nome": nome, "telefone": telefone}
            contatos.append(contato)
            print(f"✅ Contato '{nome}' adicionado com sucesso!")

        elif opcao == "2":
            if not contatos:
                print("📭 Nenhum contato cadastrado.")
            else:
                linha()
                print(f"{'NOME':<25}{'TELEFONE':<20}")
                linha()
                for c in contatos:
                    print(f"{c['nome']:<25}{c['telefone']:<20}")
                linha()

        elif opcao == "3":
            if not contatos:
                print("⚠️ Lista vazia! Nenhum contato para remover.")
            else:
                nome_remover = input("Digite o nome do contato para remover: ").strip()
                removido = False
                for c in contatos:
                    if c["nome"].lower() == nome_remover.lower():
                        contatos.remove(c)
                        removido = True
                        print(f"🗑️ Contato '{nome_remover}' removido com sucesso!")
                        break
                if not removido:
                    print(f"❌ Contato '{nome_remover}' não encontrado.")

        elif opcao == "4" or opcao.lower() == "sair":
            print("👋 Encerrando o programa. Até logo!")
            break

        else:
            print("❌ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()