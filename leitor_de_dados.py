from types import SimpleNamespace
from collections import defaultdict
import math
from statistics import mean, stdev
import pandas as pd


def ler_tabela(caminho_arquivo, separador=";"):
    with open(caminho_arquivo, "r") as arquivo:
        linhas = [linha.strip() for linha in arquivo if linha.strip()]

    cabecalho = linhas[0].split(separador)

    registros = []

    for linha in linhas[1:]:
        valores = linha.split(separador)
        registro = SimpleNamespace(**dict(zip(cabecalho, valores)))
        registros.append(registro)

    return registros


def imprimir_medias_nacionais(registros):
    soma_cn = soma_ch = soma_lc = soma_mt = soma_red = 0
    quantidade = 0

    # listas para desvio padrão
    vals_cn = []
    vals_ch = []
    vals_lc = []
    vals_mt = []
    vals_red = []

    for r in registros:
        try:
            cn = float(r.NU_NOTA_CN)
            ch = float(r.NU_NOTA_CH)
            lc = float(r.NU_NOTA_LC)
            mt = float(r.NU_NOTA_MT)
            red = float(r.NU_NOTA_REDACAO)

            soma_cn += cn
            soma_ch += ch
            soma_lc += lc
            soma_mt += mt
            soma_red += red

            vals_cn.append(cn)
            vals_ch.append(ch)
            vals_lc.append(lc)
            vals_mt.append(mt)
            vals_red.append(red)

            quantidade += 1

        except (ValueError, AttributeError):
            continue

    if quantidade == 0:
        print("Nenhum registro válido encontrado.")
        return

    # médias
    media_cn = soma_cn / quantidade
    media_ch = soma_ch / quantidade
    media_lc = soma_lc / quantidade
    media_mt = soma_mt / quantidade
    media_red = soma_red / quantidade

    def desvio_padrao(valores, media):
        return math.sqrt(sum((x - media) ** 2 for x in valores) / len(valores))

    dp_cn = desvio_padrao(vals_cn, media_cn)
    dp_ch = desvio_padrao(vals_ch, media_ch)
    dp_lc = desvio_padrao(vals_lc, media_lc)
    dp_mt = desvio_padrao(vals_mt, media_mt)
    dp_red = desvio_padrao(vals_red, media_red)

    media_geral = (media_cn + media_ch + media_lc + media_mt + media_red) / 5

    print("╔════════════════════════════════════════════════════╗")
    print("║              MÉDIAS NACIONAIS ENEM                ║")
    print("╠════════════════════════════════════════════════════╣")

    print(f"║ CN  Média: {media_cn:7.2f}  DP: {dp_cn:7.2f} ║")
    print(f"║ CH  Média: {media_ch:7.2f}  DP: {dp_ch:7.2f} ║")
    print(f"║ LC  Média: {media_lc:7.2f}  DP: {dp_lc:7.2f} ║")
    print(f"║ MT  Média: {media_mt:7.2f}  DP: {dp_mt:7.2f} ║")
    print(f"║ RED Média: {media_red:7.2f}  DP: {dp_red:7.2f} ║")

    print("╠════════════════════════════════════════════════════╣")
    print(f"║ MÉDIA GERAL          : {media_geral:7.2f}         ║")
    print("╚════════════════════════════════════════════════════╝")


    

def imprimir_media_por_estado(registros):
    soma_estados = defaultdict(float)
    quantidade_estados = defaultdict(int)
    valores_estados = defaultdict(list)

    for r in registros:
        try:
            media_aluno = (
                float(r.NU_NOTA_CN) +
                float(r.NU_NOTA_CH) +
                float(r.NU_NOTA_LC) +
                float(r.NU_NOTA_MT) +
                float(r.NU_NOTA_REDACAO)
            ) / 5

            estado = r.SG_UF_ESC

            soma_estados[estado] += media_aluno
            quantidade_estados[estado] += 1
            valores_estados[estado].append(media_aluno)

        except (ValueError, AttributeError):
            continue

    def desvio_padrao(valores, media):
        return math.sqrt(sum((x - media) ** 2 for x in valores) / len(valores))

    medias = []

    for estado in soma_estados:
        media_estado = soma_estados[estado] / quantidade_estados[estado]
        dp_estado = desvio_padrao(valores_estados[estado], media_estado)

        medias.append((estado, media_estado, dp_estado, quantidade_estados[estado]))

    medias.sort(key=lambda x: x[1], reverse=True)

    print("╔══════╦══════════╦══════════╦══════════════╗")
    print("║ UF   ║ Média    ║ DP       ║ Participantes║")
    print("╠══════╬══════════╬══════════╬══════════════╣")

    for uf, media, dp, qtd in medias:
        print(f"║ {uf:<4} ║ {media:7.2f} ║ {dp:7.2f} ║ {qtd:12} ║")

    print("╚══════╩══════════╩══════════╩══════════════╝")

def imprimir_resultado(registro):
    print("╔════════════════════════════════════════════════════╗")
    print("║                RESULTADO DO ENEM                  ║")
    print("╠════════════════════════════════════════════════════╣")
    print(f"║ Escola: {registro.CO_ESCOLA:<41}║")
    print(f"║ Cidade: {registro.NO_MUNICIPIO_ESC:<41}║")
    print(f"║ Estado: {registro.SG_UF_ESC:<41}║")
    print("╠════════════════════════════════════════════════════╣")
    print(f"║ Ciências da Natureza : {float(registro.NU_NOTA_CN):6.1f}               ║")
    print(f"║ Ciências Humanas     : {float(registro.NU_NOTA_CH):6.1f}               ║")
    print(f"║ Linguagens           : {float(registro.NU_NOTA_LC):6.1f}               ║")
    print(f"║ Matemática           : {float(registro.NU_NOTA_MT):6.1f}               ║")
    print(f"║ Redação              : {float(registro.NU_NOTA_REDACAO):6.1f}               ║")
    print("╠════════════════════════════════════════════════════╣")

    media = (
        float(registro.NU_NOTA_CN) +
        float(registro.NU_NOTA_CH) +
        float(registro.NU_NOTA_LC) +
        float(registro.NU_NOTA_MT) +
        float(registro.NU_NOTA_REDACAO)
    ) / 5

    print(f"║ MÉDIA GERAL          : {media:6.1f}               ║")
    print("╚════════════════════════════════════════════════════╝")

def registro_valido(r):
    return (
        r.NU_NOTA_CN and
        r.NU_NOTA_CH and
        r.NU_NOTA_LC and
        r.NU_NOTA_MT and
        r.NU_NOTA_REDACAO
    )

def nota_valida(valor):
    try:
        return float(valor)
    except:
        return None

resultado = {}



caminho_arquivo = 'RESULTADOS_2025.csv'
registros = ler_tabela(caminho_arquivo)

#imprimir_medias_nacionais(registros)
#imprimir_media_por_estado(registros)

escolas = defaultdict(list)

'''
registros_cristalina = []


for r in registros:
    if registro_valido(r):
        if r.NO_MUNICIPIO_ESC == 'Cristalina' and r.SG_UF_ESC == 'GO':
            registros_cristalina.append(r)

escolhidos = registros_cristalina


'''
cod_ifgoianos = [52063909,52070913,52071979 ,52096408 ,52100871 ,52100898 ,52100901 ,52100928 ,52100936,52037045,52053245,52095924,52096009,52096483,52097226,52097234,52099385,52099393,52099830,52099849,52105202,52202372,52188434]

registros_filtrados = []

for r in registros:
    if registro_valido(r):
        if r.CO_ESCOLA != '' and int(r.CO_ESCOLA) in cod_ifgoianos:
            registros_filtrados.append(r)

escolhidos = registros_filtrados


for r in escolhidos:
    escolas[r.CO_ESCOLA].append(r)

for codigo, lista in escolas.items():
    medias_alunos = []

    for r in lista:
        notas = [
            nota_valida(r.NU_NOTA_CN),
            nota_valida(r.NU_NOTA_CH),
            nota_valida(r.NU_NOTA_MT),
            nota_valida(r.NU_NOTA_LC)
        ]

        # ignora aluno se qualquer nota for inválida
        if None in notas:
            continue

        medias_alunos.append(sum(notas) / 4)

    if medias_alunos:
        resultado[codigo] = {
            "media": mean(medias_alunos),
            "desvio_padrao": stdev(medias_alunos) if len(medias_alunos) > 1 else 0
        }

df = pd.DataFrame.from_dict(resultado, orient='index')
df.index.name = "CO_ESCOLA"

print(df.sort_values("media", ascending=False))
