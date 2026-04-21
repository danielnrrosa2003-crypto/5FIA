import os
from collections import defaultdict

# ================= FUNÇÕES =================

def ler_txt(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        return f.read()


def classificar_texto(texto):
    texto = texto.lower()

    categorias = {
        "Família": [],
        "Falecimento": [],
        "Funcionário": [],
        "Fisco": [],
        "Falência": []
    }

    palavras_chave = {
        "Família": ["casamento", "filho", "filhos", "divórcio", "divorcio"],
        "Falecimento": ["morte", "falecimento", "inventário", "testamento"],
        "Funcionário": ["empregado", "funcionário", "trabalhista", "processo", "rescisão"],
        "Fisco": ["imposto", "impostos", "tributo", "tributos", "receita federal", "dívida", "dívidas"],
        "Falência": ["falência", "insolvência", "recuperação judicial", "endividamento"]
    }

    for categoria, palavras in palavras_chave.items():
        for palavra in palavras:
            if palavra in texto:
                categorias[categoria].append(palavra)

    return categorias

# Aqui o programa gera um relatório com base nas categorias encontradas, indicando os indicadores relevantes para cada categoria. Se nenhuma categoria for encontrada, o relatório indicará que não há indícios relevantes.
def gerar_diagnostico(categorias):
    relatorio = "\n=== RELATÓRIO DE ANÁLISE PATRIMONIAL AUTOMATIZADA ===\n"

    analise = {
        "Família": ("Risco relacionado à estrutura familiar e sucessão patrimonial.", "MÉDIO"),
        "Falecimento": ("Necessidade potencial de planejamento sucessório.", "MÉDIO"),
        "Funcionário": ("Possíveis riscos trabalhistas identificados.", "ALTO"),
        "Fisco": ("Indícios de pendências fiscais ou tributárias.", "ALTO"),
        "Falência": ("Risco financeiro ou indícios de insolvência.", "ALTO")
    }

    encontrou = False

    for cat, itens in categorias.items():
        if itens:
            encontrou = True
            descricao, nivel = analise[cat]

            relatorio += f"\n[{cat}]\n"
            relatorio += f"Indicadores: {', '.join(set(itens))}\n"
            relatorio += f"Análise: {descricao}\n"
            relatorio += f"Nível de atenção: {nivel}\n"
            relatorio += "Recomendação: Avaliação jurídica especializada.\n"

    if not encontrou:
        relatorio += "\nSem indícios relevantes.\n"

    return relatorio
# Aqui, lista de arquivos no txt, mantenha na mesma pasta do programa
def listar_arquivos_txt(pasta):
    return [f for f in os.listdir(pasta) if f.endswith(".txt")]

# Aqui o usuário escolhe o arquivo para análise, baseado na lista de arquivos txt encontrados
def escolher_arquivo(arquivos):
    print("\nArquivos disponíveis:\n")
    for i, nome in enumerate(arquivos):
        print(f"{i + 1} - {nome}")

    escolha = int(input("\nEscolha o número do arquivo: ")) - 1
    return arquivos[escolha]


# ================= EXECUÇÃO =================

pasta = "."

arquivos = listar_arquivos_txt(pasta)

if not arquivos:
    print("Nenhum arquivo .txt encontrado.")
else:
    arquivo_escolhido = escolher_arquivo(arquivos)
    caminho_completo = os.path.join(pasta, arquivo_escolhido)

    texto = ler_txt(caminho_completo)
    categorias = classificar_texto(texto)
    resultado = gerar_diagnostico(categorias)

    print(resultado)
    print("\nTEXTO LIDO:\n")
print(texto)
print("\nTAMANHO:", len(texto))