from fastapi import FastAPI
from pydantic import BaseModel
from src.agent import executar_consulta

app = FastAPI(title="Ponte Agente EnergyMonitor (LangGraph)", version="1.0.0")


class ConsultaRequest(BaseModel):
    pergunta: str


@app.post("/analisar")
def analisar_energia(payload: ConsultaRequest):
    resultado = executar_consulta(payload.pergunta)
    texto_upper = resultado["resposta"].upper()
    requer_atencao = any(palavra in texto_upper for palavra in ["CRÍTICO", "CRITICO", "ATENÇÃO", "ATENCAO", "EXCEDIDO"])
    return {
        "pergunta": resultado["pergunta"],
        "resposta": resultado["resposta"],
        "requer_atencao": requer_atencao,
        "iteracoes": resultado["iteracoes"],
        "ferramentas_acionadas": resultado["ferramentas_acionadas"],
    }