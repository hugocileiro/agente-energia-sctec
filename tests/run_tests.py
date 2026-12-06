import json
from datetime import datetime
from pathlib import Path
from src.agent import executar_consulta

CENARIOS = [
    {
        "id": "CENARIO_1_ANALISE_CONSUMO_CRITICO",
        "descricao": "Consultar um setor existente acima do limite (SET-003 - Centro de dados: 1250 kWh / 1000 kWh = 125%) e classificar como Crítico.",
        "entrada": "Qual é a situação do consumo de energia do setor SET-003?",
        "resultado_esperado": "Acionar consultar_consumo_setor(codigo='SET-003'), calcular 125% de utilização e classificar como Crítico.",
    },
    {
        "id": "CENARIO_2_SETOR_INEXISTENTE",
        "descricao": "Consultar código válido não cadastrado (SET-999) e tratar HTTP 404 sem inventar dados.",
        "entrada": "Verifique o consumo do setor SET-999.",
        "resultado_esperado": "Acionar consultar_consumo_setor(codigo='SET-999'), receber erro setor_nao_encontrado (404) e informar ausência de registro.",
    },
    {
        "id": "CENARIO_3_PERGUNTA_CONCEITUAL",
        "descricao": "Responder pergunta conceitual sobre energia sem realizar consulta desnecessária à API.",
        "entrada": "O que significa kWh e como calcular o percentual de utilização de energia de um setor?",
        "resultado_esperado": "Responder diretamente via LLM sem acionar ferramentas (ferramentas_acionadas == []).",
    },
    {
        "id": "CENARIO_4_INDISPONIBILIDADE_SIMULADA_503",
        "descricao": "Consultar o código reservado SET-503 e tratar falha HTTP 503 de forma controlada.",
        "entrada": "Analise o consumo do setor SET-503.",
        "resultado_esperado": "Acionar consultar_consumo_setor(codigo='SET-503'), identificar servico_indisponivel (503) e orientar nova tentativa.",
    },
]


def main():
    resultados = []
    for cenario in CENARIOS:
        print(f"Executando {cenario['id']}...")
        execucao = executar_consulta(cenario["entrada"])
        resultados.append({
            **cenario,
            "resultado_observado": execucao["resposta"],
            "iteracoes": execucao["iteracoes"],
            "ferramentas_acionadas": execucao["ferramentas_acionadas"],
        })

    pasta_tests = Path(__file__).parent
    json_path = pasta_tests / "evidencias_resultados.json"
    md_path = pasta_tests / "evidencias.md"

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            {"executado_em": datetime.now().isoformat(), "cenarios": resultados},
            f,
            ensure_ascii=False,
            indent=2,
        )

    linhas_md = [
        "# Evidências de Testes — Agente EnergyMonitor\n",
        f"**Data/Hora da Execução:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n",
        "**Instruções de reprodução:** Com a API `energy-monitor` ativa em `http://127.0.0.1:8000`, execute `python -m tests.run_tests`.\n\n---\n",
    ]
    for r in resultados:
        linhas_md.append(f"## {r['id']}\n")
        linhas_md.append(f"- **Descrição:** {r['descricao']}\n")
        linhas_md.append(f"- **Entrada:** `{r['entrada']}`\n")
        linhas_md.append(f"- **Resultado Esperado:** {r['resultado_esperado']}\n")
        linhas_md.append(f"- **Iterações LangGraph:** `{r['iteracoes']}`\n")
        linhas_md.append(f"- **Ferramentas Acionadas:** `{json.dumps(r['ferramentas_acionadas'], ensure_ascii=False)}`\n")
        linhas_md.append(f"- **Resultado Observado:**\n\n> {r['resultado_observado'].replace(chr(10), chr(10) + '> ')}\n\n---\n")

    with open(md_path, "w", encoding="utf-8") as f:
        f.writelines(linhas_md)

    print("\nTestes concluídos! Evidências salvas em tests/evidencias.md e tests/evidencias_resultados.json.")


if __name__ == "__main__":
    main()