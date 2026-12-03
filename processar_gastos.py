import json


def carregar_gastos(caminho_arquivo):
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {caminho_arquivo}. Usando lista vazia.")
        return []
    except json.JSONDecodeError:
        print(f"JSON inválido em: {caminho_arquivo}. Usando lista vazia.")
        return []


def calcular_resumo(gastos):
    if not gastos:
        return {
            "total_fixo": 0,
            "total_variavel": 0,
            "total_geral": 0,
            "maior_gasto": 0,
            "quantidade_validos": 0,
            "gasto_medio": 0
        }

    fixos = []
    variaveis = []

    for gasto in gastos:
        valor = gasto.get("valor")
        categoria = gasto.get("categoria")

        if valor is not None:
            if categoria == "fixo":
                fixos.append(valor)
            elif categoria == "variavel":
                variaveis.append(valor)

    total_fixo = sum(fixos)
    total_variavel = sum(variaveis)
    total_geral = total_fixo + total_variavel

    todos_validos = fixos + variaveis
    maior_gasto = max(todos_validos) if todos_validos else 0
    quantidade_validos = len(todos_validos)
    gasto_medio = round(total_geral / quantidade_validos, 2) if quantidade_validos > 0 else 0

    return {
        "total_fixo": total_fixo,
        "total_variavel": total_variavel,
        "total_geral": total_geral,
        "maior_gasto": maior_gasto,
        "quantidade_validos": quantidade_validos,
        "gasto_medio": gasto_medio
    }


def salvar_resumo(caminho_saida, resumo):
    with open(caminho_saida, "w", encoding="utf-8") as saida:
        json.dump(resumo, saida, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    gastos = carregar_gastos("gastos.json")
    resumo = calcular_resumo(gastos)
    salvar_resumo("resumo_gastos.json", resumo)
    print("Resumo salvo com sucesso:")
    print(resumo)
