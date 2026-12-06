# ⚡ Agente Inteligente de Monitoramento de Consumo de Energia

**LangGraph + Google Gemini + FastAPI + n8n**

Agente de Inteligência Artificial para monitoramento, classificação e análise de consumo de energia elétrica por setor, integrado à API EnergyMonitor e a um fluxo automatizado de alertas utilizando n8n.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/LangGraph-Agent%20Orchestration-green" />
  <img src="https://img.shields.io/badge/Google-Gemini-orange?logo=google" />
  <img src="https://img.shields.io/badge/FastAPI-REST%20API-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/n8n-Automation-red?logo=n8n" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
</p>

---

## 📋 Sobre o Projeto

Este projeto foi desenvolvido como parte da atividade avaliativa de recuperação do módulo **Agentes de IA**, do programa SCTEC — CT Aperfeiçoar.

A solução consiste em um agente inteligente capaz de interpretar solicitações em linguagem natural, consultar dados de consumo energético por setor e classificar automaticamente os níveis de utilização em relação aos limites operacionais estabelecidos.

A aplicação utiliza o **LangGraph** para controlar o fluxo de execução e tomada de decisão, o **Google Gemini** para interpretação das solicitações e seleção de ferramentas, e o **n8n** para automatizar o recebimento de consultas e o encaminhamento de alertas.

Os dados utilizados são disponibilizados pela API EnergyMonitor, com registros referentes a novembro de 2026.

### 🎯 Objetivos

- Interpretar solicitações em linguagem natural sobre consumo energético.
- Consultar informações de consumo por setor através de uma API REST.
- Calcular o percentual de utilização em relação ao limite estabelecido.
- Classificar automaticamente os setores em Normal, Atenção ou Crítico.
- Responder perguntas conceituais sobre consumo e eficiência energética sem consultas desnecessárias à API.
- Tratar falhas de comunicação, códigos inválidos e setores inexistentes.
- Automatizar o direcionamento de alertas utilizando n8n.
- Implementar controles de execução e segurança para garantir respostas confiáveis.

---

## 🏗️ Arquitetura da Solução

A arquitetura foi desenvolvida com o LangGraph como núcleo de orquestração do agente. O Gemini interpreta as solicitações e decide quando acionar ferramentas Python, enquanto o n8n atua como camada complementar de automação.

### Diagrama de arquitetura

```mermaid
flowchart TD
    A["Usuário / CLI / Webhook n8n"] --> B["Agente LangGraph"]
    B --> C["Google Gemini"]
    C --> D{"Decisão Condicional"}
    D -->|Acionar ferramenta| E["ToolNode"]
    E --> F["Ferramentas Python"]
    F --> G["API EnergyMonitor"]
    G --> F
    F --> B
    D -->|Resposta direta| H["Resposta Final"]
    H --> I["CLI / FastAPI / n8n"]
```

### Fluxo de funcionamento

1. O usuário envia uma solicitação em linguagem natural.
2. O agente recebe a mensagem e utiliza o Gemini para interpretar a intenção.
3. O LangGraph avalia se é necessário consultar informações na API.
4. Caso necessário, o agente aciona uma ferramenta Python por meio do ToolNode.
5. A ferramenta realiza uma requisição HTTP à API EnergyMonitor.
6. Os dados retornados são validados e utilizados para calcular o percentual de consumo.
7. O setor recebe uma classificação conforme as regras estabelecidas.
8. O resultado retorna ao agente, que elabora uma resposta contextualizada.
9. Quando a solicitação é realizada pelo n8n, o resultado é direcionado para o fluxo de alerta ou consulta normal.

---

## 🧰 Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.11+ | Linguagem principal |
| LangGraph | Orquestração do agente e controle de fluxo |
| LangChain | Integração com ferramentas e modelos de linguagem |
| Google Gemini | Interpretação de linguagem natural e tomada de decisão |
| langchain-google-genai | Integração com o modelo Gemini |
| HTTPX | Comunicação HTTP com a API |
| FastAPI | Dispon