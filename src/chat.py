from search import search_prompt

def main():
    chain = search_prompt()

    if not chain:
        print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
        return

    print("\nBem-vindo(a) ao chat de consulta de informações das empresas!")
    print("Digite \"sair\" para encerrar...")

    while True:
        question = input("\nPERGUNTA: ").strip()

        if not question:
            continue

        if question.lower() == "sair":
            print("\nAté mais!")
            break

        try:
            answer = chain.invoke(question)

            print(f"RESPOSTA: {answer}")
        except Exception as e:
            print(f"\nFalha na consulta: {e}\n")

if __name__ == "__main__":
    main()