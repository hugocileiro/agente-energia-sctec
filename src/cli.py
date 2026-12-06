from src.agent import executar_consulta


def main():
    print("=" * 65)
    print("⚡ AGENTE DE MONITORAMENTO DE ENERGIA (LangGraph + Gemini)")
    print("Digite sua dúvida sobre o consumo dos setores ou 'sair'.")
    print("=" * 65)

    while True:
        pergunta = input("\nVocê: ").strip()
        if not pergunta:
            continue
        if pergunta.lower() in {"sair", "exit", "quit"}:
            print("Encerrando o agente.")
            break

        resultado = executar_consulta(pergunta)
        print(f"\n[Auditoria LangGraph] Iterações: {resultado['iteracoes']} | Tools: {resultado['ferramentas_acionadas']}")
        print(f"\nAgente:\n{resultado['resposta']}")


if __name__ == "__main__":
    main()