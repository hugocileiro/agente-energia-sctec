import re
import httpx
from langchain_core.tools import tool
from src.config import ENERGY_API_URL, HTTP_TIMEOUT

PADRAO_CODIGO_SETOR = re.compile(r"^SET-[0-9]{3}$")


def _classificar_consumo(consumo_kwh: float, limite_kwh: float) -> dict:
    """Aplica as regras oficiais de análise de consumo sem arredondar antes de comparar."""
    percentual = (consumo_kwh / limite_kwh) * 100.0
    if percentual < 80.0:
        situacao = "Normal"
        requer_atencao = False
    elif percentual < 100.0:
        situacao = "Atenção"
        requer_atencao = True
    else:
        situacao = "Crítico"
        requer_atencao = True

    return {
        "percentual_utilizacao": round(percentual, 3),
        "situacao": situacao,
        "requer_atencao": requer_atencao,
        "saldo_kwh": round(limite_kwh - consumo_kwh, 2),
    }


def _validar_payload_setor(dados: dict) -> bool:
    """Verifica integridade mínima dos campos retornados pela API."""
    campos_obrigatorios = {"codigo", "nome", "categoria", "consumo_kwh", "limite_kwh", "unidade"}
    if not campos_obrigatorios.issubset(dados.keys()):
        return False
    consumo = dados.get("consumo_kwh")
    limite = dados.get("limite_kwh")
    return isinstance(consumo, (int, float)) and isinstance(limite, (int, float)) and limite > 0


@tool
def consultar_consumo_setor(codigo: str) -> dict:
    """Consulta o consumo de energia elétrica de um setor específico pelo seu código (formato SET-XXX, ex: SET-001)."""
    codigo_limpo = str(codigo).strip()

    if not PADRAO_CODIGO_SETOR.match(codigo_limpo):
        return {
            "sucesso": False,
            "erro": "codigo_invalido",
            "mensagem": f"Código '{codigo_limpo}' fora do padrão exigido SET-XXX (três dígitos em maiúsculo, ex: SET-001).",
        }

    try:
        resp = httpx.get(f"{ENERGY_API_URL}/consumo/{codigo_limpo}", timeout=HTTP_TIMEOUT)
    except httpx.TimeoutException:
        return {
            "sucesso": False,
            "erro": "timeout_api",
            "mensagem": "A API EnergyMonitor excedeu o tempo limite de resposta.",
        }
    except httpx.ConnectError:
        return {
            "sucesso": False,
            "erro": "conexao_recusada",
            "mensagem": "Não foi possível conectar à API EnergyMonitor (verifique se o servidor está ativo na porta 8000).",
        }

    if resp.status_code == 200:
        dados = resp.json()
        if not _validar_payload_setor(dados):
            return {
                "sucesso": False,
                "erro": "dados_corrompidos",
                "mensagem": "A API retornou um registro incompleto ou com limite inválido.",
            }
        analise = _classificar_consumo(dados["consumo_kwh"], dados["limite_kwh"])
        return {
            "sucesso": True,
            "mes_referencia": "Novembro de 2026",
            "dados": dados,
            "analise": analise,
        }

    corpo_erro = resp.json() if resp.headers.get("content-type", "").startswith("application/json") else {}
    return {
        "sucesso": False,
        "http_status": resp.status_code,
        "erro": corpo_erro.get("erro", f"http_{resp.status_code}"),
        "mensagem": corpo_erro.get("mensagem", "Falha ao consultar o setor na API."),
    }


@tool
def listar_consumo_setores(categoria: str = "") -> dict:
    """Lista todos os setores monitorados e suas análises de consumo, com filtro opcional por categoria (ex: Infraestrutura, Industrial)."""
    params = {"categoria": categoria.strip()} if categoria and categoria.strip() else None

    try:
        resp = httpx.get(f"{ENERGY_API_URL}/consumo", params=params, timeout=HTTP_TIMEOUT)
    except (httpx.TimeoutException, httpx.ConnectError):
        return {
            "sucesso": False,
            "erro": "falha_comunicacao",
            "mensagem": "Não foi possível obter a lista de setores na API EnergyMonitor.",
        }

    if resp.status_code != 200:
        return {
            "sucesso": False,
            "http_status": resp.status_code,
            "mensagem": "Erro interno ao listar setores na API.",
        }

    corpo = resp.json()
    itens_analisados = []
    for item in corpo.get("itens", []):
        if _validar_payload_setor(item):
            itens_analisados.append({
                **item,
                "analise": _classificar_consumo(item["consumo_kwh"], item["limite_kwh"]),
            })

    return {
        "sucesso": True,
        "mes_referencia": "Novembro de 2026",
        "total": corpo.get("total", len(itens_analisados)),
        "itens": itens_analisados,
    }


FERRAMENTAS_ENERGIA = [consultar_consumo_setor, listar_consumo_setores]