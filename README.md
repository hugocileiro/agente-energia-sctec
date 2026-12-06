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
| FastAPI | Disponibilização do agente por API REST |
| Uvicorn | Servidor ASGI |
| n8n | Automação de fluxos e roteamento de alertas |
| EnergyMonitor API | Fonte dos dados de consumo energético |

---

## 📁 Estrutura do Projeto

```text
agente-energia-sctec/
│
├── n8n/
│   ├── evidencia_execucao_n8n.png
│   └── workflow_energia.json
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── tools.py
│   ├── agent.py
│   ├── server.py
│   └── cli.py
│
├── tests/
│   ├── evidencias.md
│   ├── evidencias_resultados.json
│   └── run_tests.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

### Descrição dos componentes

| Arquivo | Responsabilidade |
|---|---|
| `src/config.py` | Carregamento das configurações, variáveis de ambiente, URL da API, modelo e limite de iterações |
| `src/tools.py` | Implementação das ferramentas Python, validação dos dados e classificação do consumo |
| `src/agent.py` | Definição do estado compartilhado, System Prompt, nós e fluxo LangGraph |
| `src/server.py` | API ponte FastAPI para integração com o n8n |
| `src/cli.py` | Interface interativa via terminal |
| `n8n/workflow_energia.json` | Workflow de automação para recebimento de consultas e geração de alertas |
| `n8n/evidencia_execucao_n8n.png` | Evidência visual da execução do workflow |
| `tests/run_tests.py` | Execução automatizada dos cenários de validação |
| `tests/evidencias.md` | Documentação dos cenários e resultados observados |
| `tests/evidencias_resultados.json` | Resultados estruturados dos testes |
| `.env.example` | Modelo de configuração das variáveis de ambiente |
| `requirements.txt` | Dependências Python do projeto |

---

## 📊 Regras de Classificação do Consumo

A classificação dos setores é realizada programaticamente, utilizando os valores de consumo e limite retornados pela API EnergyMonitor.

O percentual de utilização é calculado pela seguinte fórmula:

\[
\text{Utilização (\%)} =
\frac{\text{consumo\_kwh}}{\text{limite\_kwh}} \times 100
\]

O cálculo utiliza os valores originais, sem arredondamento prévio, para garantir que a classificação respeite os limites estabelecidos.

### Critérios de classificação

| Classificação | Condição | Significado |
|---|---|---|
| 🟢 Normal | Abaixo de 80% | Consumo dentro da faixa operacional normal |
| 🟡 Atenção | Igual ou superior a 80% e inferior a 100% | Consumo próximo do limite estabelecido |
| 🔴 Crítico | Igual ou superior a 100% | Consumo atingiu ou ultrapassou o limite |

### Exemplos de classificação

| Consumo | Limite | Utilização | Classificação |
|---:|---:|---:|---|
| 500 kWh | 1.000 kWh | 50% | 🟢 Normal |
| 850 kWh | 1.000 kWh | 85% | 🟡 Atenção |
| 1.000 kWh | 1.000 kWh | 100% | 🔴 Crítico |
| 1.250 kWh | 1.000 kWh | 125% | 🔴 Crítico |

**Importante:** os valores utilizados na classificação são calculados sem arredondamento intermediário. A apresentação visual do percentual pode utilizar casas decimais, sem alterar a classificação original.

---

## 🔧 Ferramentas do Agente

O agente utiliza ferramentas Python integradas ao LangGraph para consultar e processar informações da API EnergyMonitor.

### `consultar_consumo_setor`

Realiza a consulta de consumo energético de um setor específico utilizando seu código identificador.

**Funcionalidades:**

- Validação do código do setor.
- Consulta à API EnergyMonitor via HTTPX.
- Validação do esquema e dos tipos dos dados retornados.
- Cálculo do percentual de utilização.
- Classificação automática do consumo.
- Tratamento de erros HTTP e falhas de conexão.

**Formato esperado dos códigos:**

```text
SET-001
SET-002
SET-003
```

Validação por expressão regular:

```regex
^SET-[0-9]{3}$
```

O agente também pode interpretar perguntas conceituais sobre energia elétrica, kWh e limites de consumo sem acionar ferramentas desnecessariamente.

---

## 🧠 Inteligência Artificial e LangGraph

O Google Gemini é responsável pela interpretação das solicitações e pela decisão de utilização das ferramentas.

O LangGraph controla o fluxo de execução, mantendo o estado compartilhado e permitindo transições condicionais entre o nó do agente e o nó de ferramentas.

### Comportamentos implementados

- **Interpretação contextual:** compreende perguntas sobre consumo energético.
- **Tool Calling:** seleciona ferramentas de consulta quando necessário.
- **Decisão autônoma:** identifica quando responder diretamente ou consultar a API.
- **Classificação determinística:** utiliza regras Python para definir os níveis de consumo.
- **Tratamento de falhas:** evita apresentar informações inexistentes ou inventadas.
- **Controle de execução:** limita as iterações para evitar loops indefinidos.
- **Escopo somente leitura:** não realiza alterações nos registros da API.

### Controle de iterações

O agente possui um limite explícito de execução:

```python
MAX_ITERACOES = 4
```

Esse mecanismo ajuda a controlar o fluxo de chamadas e evita execuções excessivas de ferramentas.

---

## 🔄 Automação Complementar com n8n

A integração com o n8n permite automatizar o recebimento de solicitações, o processamento pelo agente e o direcionamento de alertas conforme a classificação do consumo energético.

O n8n não substitui a lógica de decisão do LangGraph. Ele atua como camada complementar de automação e roteamento.

### Fluxo de automação

```mermaid
flowchart TD
    A["Webhook: Solicitação de Análise"] --> B["HTTP Request: FastAPI"]
    B --> C["Agente LangGraph + Gemini"]
    C --> D{"requer_atencao?"}
    D -->|Sim| E["Gerar Alerta de Consumo"]
    D -->|Não| F["Registrar Consulta Normal"]
    E --> G["Respond to Webhook"]
    F --> G
```

### Nós utilizados

| Nó | Responsabilidade |
|---|---|
| Webhook | Recebe solicitações externas via HTTP |
| HTTP Request | Encaminha a solicitação ao servidor FastAPI |
| IF | Avalia se a análise requer atenção |
| Set | Estrutura os dados de alerta ou consulta normal |
| Respond to Webhook | Retorna a resposta consolidada ao solicitante |

### Endpoint do Webhook

```http
POST /webhook/alerta-energia
```

Exemplo de requisição:

```json
{
  "pergunta": "Analise o consumo do setor SET-003"
}
```

### Critério de roteamento

O workflow utiliza o campo booleano `requer_atencao`, retornado pelo servidor do agente.

- `true`: direciona a execução para **Gerar Alerta de Consumo**, com prioridade ALTA.
- `false`: direciona para **Registrar Consulta Normal**, com prioridade NORMAL.

A decisão sobre a necessidade de atenção é produzida pelo agente com base na classificação energética.

### Evidência de execução

A execução bem-sucedida do workflow pode ser visualizada na imagem:

![Evidência de execução do workflow n8n](n8n/evidencia_execucao_n8n.png)

---

## 🚀 Instalação e Configuração

### Pré-requisitos

- Python 3.11 ou superior.
- Git instalado.
- Conta Google com acesso à API Gemini.
- Chave de API do Google AI Studio.
- API EnergyMonitor disponível localmente.
- n8n instalado e configurado para a integração automatizada.

### 1. Iniciar a API EnergyMonitor

Antes de executar o agente, inicie a API oficial de monitoramento de energia na porta `8000`.

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

A API ficará disponível em:

```text
http://127.0.0.1:8000
```

### 2. Clonar o repositório

```bash
git clone https://github.com/SEU_USUARIO/agente-energia-sctec.git
cd agente-energia-sctec
```

Substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub.

### 3. Criar o ambiente virtual

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie o arquivo `.env` a partir do modelo disponibilizado.

**Windows:**

```powershell
Copy-Item .env.example .env
```

**Linux/macOS:**

```bash
cp .env.example .env
```

Configure as variáveis:

```env
GOOGLE_API_KEY=sua_chave_google_gemini
ENERGY_API_URL=http://127.0.0.1:8000
```

> ⚠️ Nunca compartilhe sua chave de API ou publique o arquivo `.env` no GitHub. O arquivo está protegido pelo `.gitignore`.

---

## ▶️ Executando o Projeto

### 1. Interface interativa CLI

Para executar o agente diretamente pelo terminal:

```bash
python -m src.cli
```

A interface permite enviar perguntas em linguagem natural e acompanhar as análises realizadas pelo agente.

### 2. Suíte de testes

Para executar os cenários automatizados:

```bash
python -m tests.run_tests
```

Os resultados são utilizados para validar o comportamento do agente e documentar as evidências de execução.

### 3. Servidor FastAPI para integração

Para disponibilizar o agente ao n8n, inicie o servidor ponte:

```bash
python -m uvicorn src.server:app --host 127.0.0.1 --port 8001
```

O servidor ficará disponível em:

```text
http://127.0.0.1:8001
```

Endpoint de análise:

```http
POST /analisar
```

### 4. Integração com n8n

1. Inicie o n8n.
2. Acesse a interface em `http://127.0.0.1:5678`.
3. Importe o arquivo `n8n/workflow_energia.json`.
4. Confirme que a API EnergyMonitor está ativa na porta `8000`.
5. Confirme que o servidor FastAPI está ativo na porta `8001`.
6. Publique ou ative o workflow conforme a configuração do n8n.
7. Envie uma solicitação de teste ao webhook.

**Exemplo de execução via PowerShell:**

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:5678/webhook/alerta-energia" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"pergunta": "Analise o consumo do setor SET-003"}'
```

---

## 🧪 Testes e Evidências

O projeto possui cenários de validação para verificar o comportamento do agente, a utilização das ferramentas e o tratamento de falhas.

### Cenários avaliados

| Cenário | Entrada | Resultado observado |
|---|---|---|
| Análise de consumo crítico | `SET-003` | 1.250 kWh / 1.000 kWh (125%). Classificação Crítico |
| Setor inexistente | `SET-999` | Tratamento HTTP 404 sem inventar informações |
| Pergunta conceitual | O que significa kWh? | Resposta direta via LLM, sem chamada à API |
| Indisponibilidade simulada | `SET-503` | Tratamento HTTP 503 e orientação para nova tentativa |

### Detalhamento dos resultados

**1. Análise de consumo crítico**

- Entrada: Qual é a situação do consumo de energia do setor SET-003?
- Ferramenta acionada: `consultar_consumo_setor(codigo='SET-003')`.
- Iterações: 2.
- Consumo registrado: 1.250 kWh.
- Limite estabelecido: 1.000 kWh.
- Utilização: 125%.
- Resultado: Crítico.

**2. Setor inexistente**

- Entrada: Verifique o consumo do setor SET-999.
- Ferramenta acionada: `consultar_consumo_setor(codigo='SET-999')`.
- Iterações: 2.
- Resultado: HTTP 404 (`setor_nao_encontrado`).
- Comportamento: informa que não existe registro para o setor consultado.

**3. Pergunta conceitual**

- Entrada: O que significa kWh e como calcular o percentual de utilização de energia de um setor?
- Ferramentas acionadas: nenhuma.
- Iterações: 1.
- Resultado: resposta direta pelo Gemini, sem consulta desnecessária à API.

**4. Indisponibilidade simulada**

- Entrada: Analise o consumo do setor SET-503.
- Ferramenta acionada: `consultar_consumo_setor(codigo='SET-503')`.
- Iterações: 2.
- Resultado: HTTP 503 (`servico_indisponivel`).
- Comportamento: informa a indisponibilidade e orienta nova tentativa.

### Arquivos de evidências

- [`tests/evidencias.md`](tests/evidencias.md) — relatório técnico dos cenários executados.
- [`tests/evidencias_resultados.json`](tests/evidencias_resultados.json) — resultados estruturados em JSON.

---

## 🔐 Segurança e Confiabilidade

O projeto foi desenvolvido com mecanismos de validação e controle para reduzir riscos de execução indevida e garantir a integridade das informações.

### Controles implementados

**Validação de entrada**

- Verificação do padrão de código `^SET-[0-9]{3}$`.
- Validação prévia antes das requisições HTTP.
- Conferência do esquema e dos tipos dos dados retornados pela API.

**Controle de execução**

- Limite máximo de quatro iterações no LangGraph.
- Controle do fluxo entre agente e ferramentas.
- Tratamento de exceções e falhas de comunicação.

**Escopo somente leitura**

- O agente possui exclusivamente ferramentas de consulta.
- Não realiza operações de escrita ou alteração dos registros.
- Operações como `POST /consumo` não estão disponíveis para o agente.

**Proteção de credenciais**

- Chaves de API armazenadas em variáveis de ambiente.
- Arquivo `.env` excluído do versionamento.
- Modelo de configuração disponibilizado em `.env.example`.

### Tratamento de erros

| Código / Falha | Comportamento |
|---|---|
| HTTP 404 | Setor não encontrado |
| HTTP 422 | Código ou dados inválidos |
| HTTP 503 | Serviço temporariamente indisponível |
| ConnectError | Falha de conexão tratada |
| TimeoutException | Tempo limite da requisição excedido |

O agente não deve inventar valores de consumo quando a API não disponibilizar os dados solicitados.

---

## ⚠️ Limitações Conhecidas

- A base oficial EnergyMonitor contém registros estáticos referentes exclusivamente a novembro de 2026.
- Não há suporte para análises históricas ou comparações entre diferentes meses.
- O agente não possui persistência de memória entre sessões.
- A disponibilidade da API EnergyMonitor é necessária para consultas reais.
- O n8n depende do servidor FastAPI para executar o fluxo de integração.
- O cadastro ou alteração de registros (`POST /consumo`) foi intencionalmente excluído das ferramentas do agente.

---

## 📹 Vídeo Demonstrativo

**Apresentação e demonstração prática do projeto:**

[INSERIR_LINK_DO_GOOGLE_DRIVE_AQUI]

O vídeo demonstrativo, com duração de até cinco minutos, apresenta:

1. Problema identificado e objetivo da solução.
2. Arquitetura e tecnologias utilizadas.
3. Funcionamento do agente com LangGraph e Gemini.
4. Consulta de consumo energético por setor.
5. Classificação de consumo Normal, Atenção e Crítico.
6. Tratamento de erros e situações de indisponibilidade.
7. Integração e execução do workflow no n8n.

---

## 👨‍💻 Autor

**Hugo Deleon Pereira Cileiro**

Projeto desenvolvido para a atividade avaliativa de recuperação do módulo **Agentes de IA — SCTEC | CT Aperfeiçoar**.

---

## 📄 Licença

Projeto desenvolvido para fins educacionais e demonstração prática de conceitos de Inteligência Artificial, agentes autônomos, integração de APIs e automação de processos.

