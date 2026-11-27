from langchain_core.tools import tool

from app.rag.busca import buscar


@tool
def buscar_documentos(consulta: str) -> list[dict]:
    """Busca trechos nos documentos educativos do FinBot sobre renda fixa, CDI, Selic,
    Tesouro Direto, fundos imobiliários (FIIs), ações, B3 e impostos.
    consulta: palavras-chave em português, ex.: "tabela regressiva imposto renda CDB".
    Retorna até 3 trechos com o nome do arquivo de origem no campo "fonte"."""
    resultados = buscar(consulta, k=3)
    return resultados or [{"aviso": "nenhum trecho encontrado"}]