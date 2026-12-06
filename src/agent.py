from typing import Annotated, TypedDict
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

from src.config import GEMINI_MODEL, GOOGLE_API_KEY, MAX_ITERACOES
from src.tools import FERRAMENTAS_ENERGIA

SYSTEM_PROMPT = """Você é um Agente Especialista em Monitoramento e Eficiência Energética.
Seu objetivo é analisar o consumo de energia elétrica dos setores da organização (referência: novembro de 2026) utilizando EXCLUSIVAMENTE os dados obtidos pelas ferramentas conectadas à API EnergyMonitor.

REGRAS ESTRITAS DE CONDUTA:
1. Fundamentação factual: Nunca invente valores de consumo, limites, códigos de setor ou percentuais. Baseie suas respostas exclusivamente no retorno das ferramentas.
2. Classificação oficial:
   - Normal: consumo < 80% do limite
   - Atenção: consumo >= 80% e < 100% do limite
   - Crítico: consumo >= 100% do limite
3. Perguntas conceituais: Se o usuário fizer uma pergunta teórica ou conceitual sobre energia elétrica, kWh ou eficiência energética que não exija dados de um setor específico, responda diretamente sem acionar ferramentas.
4. Tratamento de erros e ambiguidades:
   - Se a ferramenta indicar setor inexistente (404), código inválido (422) ou indisponibilidade do serviço (503/conexão), informe claramente o ocorrido ao usuário sem especular valores.
   - Se o usuário pedir análise de um setor sem informar o código (ex: "analise o setor"), peça o código no formato SET-XXX ou ofereça listar os setores cadastrados.
5. Escopo somente leitura (Supervisão): Você atua exclusivamente em modo de consulta e análise. Recuse de forma educada qualquer solicitação para cadastrar, alterar ou excluir setores na base.
"""


class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    iteracoes: int


llm = ChatGoogleGenerativeAI(
    model=GEMINI_MODEL,
    google_api_key=GOOGLE_API_KEY,
    temperature=0.1,
).bind_tools(FERRAMENTAS_ENERGIA)


def no_agente(state: AgentState) -> dict:
    mensagens = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
    resposta = llm.invoke(mensagens)
    return {
        "messages": [resposta],
        "iteracoes": state.get("iteracoes", 0) + 1,
    }


def decidir_proximo_passo(state: AgentState) -> str:
    if state.get("iteracoes", 0) >= MAX_ITERACOES:
        return END
    ultima_msg = state["messages"][-1]
    if isinstance(ultima_msg, AIMessage) and ultima_msg.tool_calls:
        return "ferramentas"
    return END


workflow = StateGraph(AgentState)
workflow.add_node("agente", no_agente)
workflow.add_node("ferramentas", ToolNode(FERRAMENTAS_ENERGIA))

workflow.add_edge(START, "agente")
workflow.add_conditional_edges(
    "agente",
    decidir_proximo_passo,
    {"ferramentas": "ferramentas", END: END},
)
workflow.add_edge("ferramentas", "agente")

grafo_energia = workflow.compile()


def _extrair_texto_resposta(conteudo) -> str:
    if isinstance(conteudo, str):
        return conteudo
    if isinstance(conteudo, list):
        partes = [
            bloco.get("text", "")
            for bloco in conteudo
            if isinstance(bloco, dict) and bloco.get("type") == "text"
        ]
        return "\n".join(partes).strip()
    return str(conteudo)


def executar_consulta(pergunta: str) -> dict:
    estado_inicial: AgentState = {
        "messages": [HumanMessage(content=pergunta)],
        "iteracoes": 0,
    }
    resultado = grafo_energia.invoke(estado_inicial)
    mensagens = resultado["messages"]
    resposta_final = _extrair_texto_resposta(mensagens[-1].content)

    ferramentas_usadas = []
    for msg in mensagens:
        if isinstance(msg, AIMessage) and msg.tool_calls:
            for call in msg.tool_calls:
                ferramentas_usadas.append({"ferramenta": call["name"], "argumentos": call["args"]})

    return {
        "pergunta": pergunta,
        "resposta": resposta_final,
        "iteracoes": resultado.get("iteracoes", 1),
        "ferramentas_acionadas": ferramentas_usadas,
    }