from search import search_prompt
from info import info_menu
from loading import Spinner

def main():
    info_menu()
    while True:
        try:
            pergunta = input("PERGUNTA: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nEncerrando. Até mais!")
            break

        if not pergunta:
            continue

        if pergunta.lower() in ("sair", "exit", "quit"):
            print("Encerrando. Até mais!")
            break

        spinner = Spinner("Buscando resposta")
        try:
            spinner.start()
            resposta = search_prompt(pergunta)
            spinner.stop()

            print(f"RESPOSTA: {resposta}")
            print("-" * 46)
            print()

        except KeyboardInterrupt:
            spinner.stop()
            print("\nOperação cancelada pelo usuário.")
            print()

        except Exception as e:
            spinner.stop()
            print(f"ERRO: Não foi possível processar. ({e})")
            print()


if __name__ == "__main__":
    main()
