# Evidências de Testes — Agente EnergyMonitor
**Data/Hora da Execução:** 05/12/2026 23:40:57
**Instruções de reprodução:** Com a API `energy-monitor` ativa em `http://127.0.0.1:8000`, execute `python -m tests.run_tests`.

---
## CENARIO_1_ANALISE_CONSUMO_CRITICO
- **Descrição:** Consultar um setor existente acima do limite (SET-003 - Centro de dados: 1250 kWh / 1000 kWh = 125%) e classificar como Crítico.
- **Entrada:** `Qual é a situação do consumo de energia do setor SET-003?`
- **Resultado Esperado:** Acionar consultar_consumo_setor(codigo='SET-003'), calcular 125% de utilização e classificar como Crítico.
- **Iterações LangGraph:** `2`
- **Ferramentas Acionadas:** `[{"ferramenta": "consultar_consumo_setor", "argumentos": {"codigo": "SET-003"}}]`
- **Resultado Observado:**

> A situação do setor **SET-003 (Centro de dados)**, referente a novembro de 2026, é **Crítica**.
> 
> Aqui estão os detalhes do consumo:
> 
> *   **Consumo atual:** 1.250 kWh
> *   **Limite estabelecido:** 1.000 kWh
> *   **Percentual de utilização:** 125%
> *   **Saldo:** -250 kWh (excedeu o limite)
> 
> Devido ao consumo ter ultrapassado 100% do limite, o setor encontra-se em estado crítico e requer atenção imediata.

---
## CENARIO_2_SETOR_INEXISTENTE
- **Descrição:** Consultar código válido não cadastrado (SET-999) e tratar HTTP 404 sem inventar dados.
- **Entrada:** `Verifique o consumo do setor SET-999.`
- **Resultado Esperado:** Acionar consultar_consumo_setor(codigo='SET-999'), receber erro setor_nao_encontrado (404) e informar ausência de registro.
- **Iterações LangGraph:** `2`
- **Ferramentas Acionadas:** `[{"ferramenta": "consultar_consumo_setor", "argumentos": {"codigo": "SET-999"}}]`
- **Resultado Observado:**

> O setor com o código **SET-999** não foi encontrado na base de dados.
> 
> Caso deseje verificar o consumo de outro setor, por favor, forneça o código correto no formato **SET-XXX**. Se preferir, posso listar todos os setores monitorados para que você possa identificar o código correto. Como deseja prosseguir?

---
## CENARIO_3_PERGUNTA_CONCEITUAL
- **Descrição:** Responder pergunta conceitual sobre energia sem realizar consulta desnecessária à API.
- **Entrada:** `O que significa kWh e como calcular o percentual de utilização de energia de um setor?`
- **Resultado Esperado:** Responder diretamente via LLM sem acionar ferramentas (ferramentas_acionadas == []).
- **Iterações LangGraph:** `1`
- **Ferramentas Acionadas:** `[]`
- **Resultado Observado:**

> O **kWh (quilowatt-hora)** é a unidade de medida de energia elétrica utilizada para quantificar o consumo. Ele representa a quantidade de energia consumida por um aparelho com potência de 1 quilowatt (1.000 watts) operando durante o período de uma hora.
> 
> Para calcular o percentual de utilização de energia de um setor em relação ao seu limite estabelecido, você deve utilizar a seguinte fórmula:
> 
> $$\text{Percentual de Utilização} = \left( \frac{\text{Consumo Atual (kWh)}}{\text{Limite do Setor (kWh)}} \right) \times 100$$
> 
> ### Exemplo prático:
> Se um setor consumiu **850 kWh** em um mês e o seu limite máximo permitido é de **1.000 kWh**:
> 
> 1. Divida o consumo pelo limite: $850 / 1.000 = 0,85$
> 2. Multiplique por 100 para obter a porcentagem: $0,85 \times 100 = 85\%$
> 
> Neste caso, o setor estaria com **85%** de utilização, o que, de acordo com as diretrizes de monitoramento, o classificaria na categoria de **Atenção** (pois está entre 80% e 100% do limite).
> 
> Se desejar que eu realize essa análise para algum setor específico da nossa base de dados, por favor, forneça o código do setor (formato SET-XXX).

---
## CENARIO_4_INDISPONIBILIDADE_SIMULADA_503
- **Descrição:** Consultar o código reservado SET-503 e tratar falha HTTP 503 de forma controlada.
- **Entrada:** `Analise o consumo do setor SET-503.`
- **Resultado Esperado:** Acionar consultar_consumo_setor(codigo='SET-503'), identificar servico_indisponivel (503) e orientar nova tentativa.
- **Iterações LangGraph:** `2`
- **Ferramentas Acionadas:** `[{"ferramenta": "consultar_consumo_setor", "argumentos": {"codigo": "SET-503"}}]`
- **Resultado Observado:**

> O serviço de monitoramento está temporariamente indisponível (erro 503). Por esse motivo, não foi possível acessar os dados de consumo do setor **SET-503** neste momento.
> 
> Por favor, tente novamente mais tarde.

---
