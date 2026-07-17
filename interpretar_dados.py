import csv
import matplotlib.pyplot as plt
from statistics import mean
from collections import defaultdict
import numpy as np
from scipy.stats import mannwhitneyu
import scipy.stats as stats
import os
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from collections import Counter


#Classe para receber os dados do CSV
class Registro:
    def __init__(self, dados):
        for chave, valor in dados.items():

            if valor == "":
                setattr(self, chave, None)

            else:
                try:
                    if "." in valor:
                        setattr(self, chave, float(valor))
                    else:
                        setattr(self, chave, int(valor))
                except ValueError:
                    setattr(self, chave, valor)



class Escola:

    def __init__(self, dados):

        for chave, valor in dados.items():

            if valor == "":
                setattr(self, chave, None)

            else:
                try:
                    if "." in valor:
                        setattr(self, chave, float(valor))
                    else:
                        setattr(self, chave, int(valor))
                except ValueError:
                    setattr(self, chave, valor)

def ler_escolas(caminho="base_escolas.csv"):

    with open(caminho, encoding="utf-8") as arq:

        leitor = csv.DictReader(arq, delimiter=";")

        for linha in leitor:
            yield Escola(linha)


def salvar_escolas(caminho = "base_escolas.csv"):
    with open(caminho, "w", newline="", encoding="utf-8") as arq:

        writer = csv.writer(arq, delimiter=";")

        writer.writerow([
            "CO_ESCOLA",
            "CO_MUNICIPIO_ESC",
            "SG_UF_ESC",
            "TP_LOCALIZACAO_ESC",
            "TP_DEPENDENCIA_ADM_ESC",
            "N",
            "MEDIA_CN",
            "MEDIA_CH",
            "MEDIA_LC",
            "MEDIA_MT",
            "MEDIA_RED"
        ])

        for (co_escola, co_municipio, SG_UF_ESC), e in escolas.items():

            writer.writerow([
                co_escola,
                co_municipio,
                SG_UF_ESC,
                e["TP_LOCALIZACAO_ESC"],
                e["TP_DEPENDENCIA_ADM_ESC"],
                e["N"],
                e["MEDIA_CN"],
                e["MEDIA_CH"],
                e["MEDIA_LC"],
                e["MEDIA_MT"],
                e["MEDIA_RED"]
            ])
                        
def mann(grupo1,grupo2):
    u, p = mannwhitneyu(
        grupo1,
        grupo2,
        alternative="two-sided"
    )

    print("U = ")
    print(u)
    print("p = ")
    print(p)
    delta, efeito = cliff_delta(grupo1, grupo2)

    print(f"Delta de Cliff = {delta:.4f}")
    print(f"Tamanho do efeito: {efeito}")
    return


def cliff_delta(grupo1, grupo2):
    """
    Calcula o Delta de Cliff a partir da estatística
    do teste de Mann-Whitney.

    Retorna:
        delta: tamanho do efeito
        interpretacao: classificação do efeito
    """

    u, p = stats.mannwhitneyu(
        grupo1,
        grupo2,
        alternative="two-sided"
    )

    n1 = len(grupo1)
    n2 = len(grupo2)

    delta = (2 * u) / (n1 * n2) - 1

    adelta = abs(delta)

    if adelta < 0.147:
        interpretacao = "desprezível"
    elif adelta < 0.33:
        interpretacao = "pequeno"
    elif adelta < 0.474:
        interpretacao = "médio"
    else:
        interpretacao = "grande"

    return delta, interpretacao


#Função para ler a base sem manter os objetos na memória, uma vez que isso consumiria mais de 10Gb de RAM
def ler_base(caminho="base_unificada.csv"):
    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")

        for linha in leitor:
            #yeldd é como um meio-return, ele vai mandar para fora da função e parar a função temporariamente, mas depois vai voltar e completar o ciclo
    
            yield Registro(linha)



def bloxpot_local():
    urbano = []
    rural = []

    for r in ler_base():
        # aplicar os comandos abaixo em uma linha de cada vez para não sobrecarregar
        media = (float(r.NU_NOTA_REDACAO) + float(r.NU_NOTA_CN) + float(r.NU_NOTA_CH) + float(r.NU_NOTA_LC) + float(r.NU_NOTA_MT))/5.0
        if r.TP_LOCALIZACAO_ESC == 1:
            urbano.append(media)
        elif r.TP_LOCALIZACAO_ESC == 2:
            rural.append(media)

    urbano.sort()
    rural.sort()

    print("Quantidade de escolas urbanas:")
    print(len(urbano))
    print("Mediana:" + str(urbano[int(len(urbano)/2)]))
    print("Quantidade de escolas rurais:")
    print("Melhor e pior:")
    print(urbano[0])
    print(urbano[-1])
    print("----------\n---------")
    print(len(rural))
    print("Mediana:" + str(rural[int(len(rural)/2)]))
    print("Melhor e pior:")
    print(rural[0])
    print(rural[-1])

    plt.figure(figsize=(6,6))

    mann(urbano,rural)

    plt.boxplot(
        [urbano, rural],
        tick_labels=["Urbana", "Rural"]
    )

    plt.ylabel("Média das notas")
    plt.title("Desempenho segundo a localização da escola")

    plt.show()


def bloxpot_estado():
    dados_estado = {}



    for r in ler_base():
        media = (
            r.NU_NOTA_CN +
            r.NU_NOTA_CH +
            r.NU_NOTA_LC +
            r.NU_NOTA_MT +
            r.NU_NOTA_REDACAO
        ) / 5

        dados_estado.setdefault(r.SG_UF_ESC, []).append(media)

    estados_ordenados = sorted(
        dados_estado.items(),
        key=lambda item: mean(item[1])
    )

    plt.figure(figsize=(14,6))

    for estado in dados_estado.keys():
        if (len(dados_estado[estado])):
            try:
                print(estado + ' - ' + str(len(dados_estado[estado])))
            except:
                print(estado)


    labels = [estado for estado, _ in estados_ordenados]
    dados = [notas for _, notas in estados_ordenados]

    plt.boxplot(
        dados,
        tick_labels=labels,
        showfliers=False
    )

    plt.ylabel("Média")
    plt.title("Distribuição das notas por estado")

    plt.xticks(rotation=90)
    plt.show()


def adicionar_reta(x, y, cor):
    coef = np.polyfit(x, y, 1)
    reta = np.poly1d(coef)

    x_ord = np.sort(x)

    plt.plot(
        x_ord,
        reta(x_ord),
        color=cor,
        linewidth=3
    )

def analise_raca(notas):

    percentual_preta = {}
    percentual_branca = {}
    percentual_amarela = {}
    percentual_parda = {}
    percentual_indigena = {}

    for r in ler_base():

        media = (
            r.NU_NOTA_CN +
            r.NU_NOTA_CH +
            r.NU_NOTA_LC +
            r.NU_NOTA_MT +
            r.NU_NOTA_REDACAO
        ) / 5

        chave = (r.NO_MUNICIPIO_ESC, r.SG_UF_ESC)

        notas[chave].append(media)

        percentual_branca[chave] = r.TP_COR_RACA_1
        percentual_preta[chave] = r.TP_COR_RACA_2
        percentual_parda[chave] = r.TP_COR_RACA_3
        percentual_amarela[chave] = r.TP_COR_RACA_4
        percentual_indigena[chave] = r.TP_COR_RACA_5

    x_branca = []
    x_preta = []
    x_parda = []
    x_amarela = []
    x_indigena = []
    y = []

    for municipio in notas:

        valor1 = percentual_branca[municipio]
        valor2 = percentual_preta[municipio]
        valor3 = percentual_parda[municipio]
        valor4 = percentual_amarela[municipio]
        valor5 = percentual_indigena[municipio]

        if valor1 is not None and valor2 is not None and valor3 is not None and valor4 is not None and valor5 is not None:
            x_branca.append(valor1)
            x_preta.append(valor2)
            x_amarela.append(valor4)
            x_parda.append(valor3)
            x_indigena.append(valor5)
            y.append(sum(notas[municipio]) / len(notas[municipio]))



    rb = np.corrcoef(x_branca, y)[0,1]
    rpr = np.corrcoef(x_preta, y)[0,1]
    ra = np.corrcoef(x_amarela, y)[0,1]
    rpa = np.corrcoef(x_parda, y)[0,1]
    ri = np.corrcoef(x_indigena, y)[0,1]

    r2b = rb*rb
    r2pr = rpr * rpr
    r2a = ra * ra
    r2pa = rpa * rpa
    r2i = ri * ri

    print(f"A Correlação de Pearson para brancos é {rb:.4f} e a correlação é R² = {r2b:.4f}")
    print(f"A Correlação de Pearson para pardos é {rpa:.4f} e a correlação é R² = {r2pa:.4f}")
    print(f"A Correlação de Pearson para pretos é {rpr:.4f} e a correlação é R² = {r2pr:.4f}")
    print(f"A Correlação de Pearson para indígenas é {ri:.4f} e a correlação é R² = {r2i:.4f}")
    print(f"A Correlação de Pearson para amarelos é {ra:.4f} e a correlação é R² = {r2a:.4f}") 
    
    
    plt.figure(figsize=(8,6))

    plt.scatter(x_branca, y, color = "blue", alpha=0.6, label = "Porcentagem dos participantes brancos")
    plt.scatter(x_preta, y, color = "black", alpha=0.6, label = "Porcentagem dos participantes pretos")
    plt.scatter(x_parda, y, color = "green", alpha=0.6, label = "Porcentagem dos participantes pardos")
    plt.scatter(x_amarela, y, color = "orange", alpha=0.6, label = "Porcentagem dos participantes amarelos")
    plt.scatter(x_indigena, y, color = "red", alpha=0.6, label = "Porcentagem dos participantes indígenas")

    plt.legend()

    plt.xlabel("Percentual de participantes por grupo racial (%)")
    plt.ylabel("Composição racial dos municípios × desempenho médio no ENEM")

    plt.title("Composição racial × desempenho médio")

    plt.grid(True)

    adicionar_reta(x_branca, y, "blue")
    adicionar_reta(x_preta, y, "black")
    adicionar_reta(x_parda, y, "green")
    adicionar_reta(x_amarela, y, "orange")
    adicionar_reta(x_indigena, y, "red")

    plt.show()



def analise_genero(notas):

    percentual_homem = {}
    percentual_mulher = {}

    for r in ler_base():

        media = (
            r.NU_NOTA_CN +
            r.NU_NOTA_CH +
            r.NU_NOTA_LC +
            r.NU_NOTA_MT +
            r.NU_NOTA_REDACAO
        ) / 5

        chave = (r.NO_MUNICIPIO_ESC, r.SG_UF_ESC)

        notas[chave].append(media)

        percentual_homem[chave] = r.TP_SEXO_M
        percentual_mulher[chave] = r.TP_SEXO_F

    x_homem = []
    x_mulher = []
    y = []

    for municipio in notas:

        valor_h = percentual_homem[municipio]
        valor_m = percentual_mulher[municipio]

        if valor_h is not None and valor_m is not None:
            x_homem.append(valor_h)
            x_mulher.append(valor_m)
            y.append(sum(notas[municipio]) / len(notas[municipio]))

    rh = np.corrcoef(x_homem, y)[0,1]
    rm = np.corrcoef(x_mulher, y)[0,1]

    r2h = rh * rh
    r2m = rm * rm

    print(f"A Correlação de Pearson para homens é {rh:.4f} e a correlação é R² = {r2h:.4f}")
    print(f"A Correlação de Pearson para mulheres é {rm:.4f} e a correlação é R² = {r2m:.4f}")

    plt.figure(figsize=(8,6))

    plt.scatter(x_homem, y, color = "blue", alpha=0.6, label = "Porcentagem dos participantes homens")
    plt.scatter(x_mulher, y, color = "pink", alpha=0.6, label = "Porcentagem dos participantes mulheres")

    plt.legend()

    plt.xlabel("Percentual de participantes por gênero (%)")
    plt.ylabel("Composição por gênero dos municípios × desempenho médio no ENEM")

    plt.title("Gênero × desempenho médio")

    plt.grid(True)

    adicionar_reta(x_homem, y, "blue")
    adicionar_reta(x_mulher, y, "pink")

    plt.show()

def analise_estado_civil(notas):
    percentual_solteiro = {}
    percentual_casado = {}
    percentual_divorciado = {}
    percentual_viuvo = {}

    for r in ler_base():

        media = (
            r.NU_NOTA_CN +
            r.NU_NOTA_CH +
            r.NU_NOTA_LC +
            r.NU_NOTA_MT +
            r.NU_NOTA_REDACAO
        ) / 5

        chave = (r.NO_MUNICIPIO_ESC, r.SG_UF_ESC)

        notas[chave].append(media)

        percentual_solteiro[chave] = r.TP_ESTADO_CIVIL_1
        percentual_casado[chave] = r.TP_ESTADO_CIVIL_2
        percentual_divorciado[chave] = r.TP_ESTADO_CIVIL_3
        percentual_viuvo[chave] = r.TP_ESTADO_CIVIL_4

    x_solteiro = []
    x_casado = []
    x_divorciado = []
    x_viuvo = []
    y = []

    for municipio in notas:

        valor_s = percentual_solteiro[municipio]
        valor_c = percentual_casado[municipio]
        valor_d = percentual_divorciado[municipio]
        valor_v = percentual_viuvo[municipio]
        
        if valor_s is not None and valor_c is not None and valor_d is not None and valor_v is not None:
            x_solteiro.append(valor_s)
            x_casado.append(valor_c)
            x_divorciado.append(valor_d)
            x_viuvo.append(valor_v)
            y.append(sum(notas[municipio]) / len(notas[municipio]))

    rs = np.corrcoef(x_solteiro, y)[0,1]
    rc = np.corrcoef(x_casado, y)[0,1]
    rd = np.corrcoef(x_divorciado, y)[0,1]
    rv = np.corrcoef(x_viuvo, y)[0,1]

    r2s = rs * rs
    r2c = rc * rc
    r2d = rd * rd
    r2v = rv * rv

    print(f"A Correlação de Pearson para solteiros é {rs:.4f} e a correlação é R² = {r2s:.4f}")
    print(f"A Correlação de Pearson para cadados é {rc:.4f} e a correlação é R² = {r2c:.4f}")
    print(f"A Correlação de Pearson para divorciados é {rd:.4f} e a correlação é R² = {r2d:.4f}")
    print(f"A Correlação de Pearson para viúvos é {rv:.4f} e a correlação é R² = {r2v:.4f}")

    plt.figure(figsize=(8,6))

    plt.scatter(x_solteiro, y, color = "blue", alpha=0.6, label = "Porcentagem dos participantes solteiros")
    plt.scatter(x_casado, y, color = "red", alpha=0.6, label = "Porcentagem dos participantes casados")
    plt.scatter(x_divorciado, y, color = "green", alpha=0.6, label = "Porcentagem dos participantes divorciados")
    plt.scatter(x_viuvo, y, color = "black", alpha=0.6, label = "Porcentagem dos participantes viúvos")

    plt.legend()

    plt.xlabel("Percentual de participantes por estado civil (%)")
    plt.ylabel("Composição por estado civil dos municípios × desempenho médio no ENEM")

    plt.title("Estado Civil × desempenho médio")

    plt.grid(True)

    adicionar_reta(x_solteiro, y, "blue")
    adicionar_reta(x_casado, y, "red")
    adicionar_reta(x_divorciado, y, "green")
    adicionar_reta(x_viuvo, y, "black")

    plt.show()


def agregar_por_escola():
    escolas = {}
    for r in ler_base():
        
        chave = (r.CO_ESCOLA, r.NO_MUNICIPIO_ESC, r.SG_UF_ESC)

        if chave not in escolas:
            escolas[chave] = {
            "TP_LOCALIZACAO_ESC": r.TP_LOCALIZACAO_ESC,
            "TP_DEPENDENCIA_ADM_ESC": r.TP_DEPENDENCIA_ADM_ESC,

            "SOMA_CN": 0.0,
            "SOMA_CH": 0.0,
            "SOMA_LC": 0.0,
            "SOMA_MT": 0.0,
            "SOMA_RED": 0.0,

            "N": 0
            }

        e = escolas[chave]

        if r.NU_NOTA_CN is not None:
            e["SOMA_CN"] += r.NU_NOTA_CN

        if r.NU_NOTA_CH is not None:
            e["SOMA_CH"] += r.NU_NOTA_CH

        if r.NU_NOTA_LC is not None:
            e["SOMA_LC"] += r.NU_NOTA_LC

        if r.NU_NOTA_MT is not None:
            e["SOMA_MT"] += r.NU_NOTA_MT

        if r.NU_NOTA_REDACAO is not None:
            e["SOMA_RED"] += r.NU_NOTA_REDACAO

        e["N"] += 1

    for chave, e in escolas.items():

        n = e["N"]

        e["MEDIA_CN"] = e["SOMA_CN"] / n
        e["MEDIA_CH"] = e["SOMA_CH"] / n
        e["MEDIA_LC"] = e["SOMA_LC"] / n
        e["MEDIA_MT"] = e["SOMA_MT"] / n
        e["MEDIA_RED"] = e["SOMA_RED"] / n

    return escolas


def kmeans_escolas():

    X = []
    escolas = []

    for e in ler_escolas():

        # Ignora escolas com dados faltantes
        if (
            e.CO_ESCOLA is None or
            e.CO_MUNICIPIO_ESC is None or
            e.SG_UF_ESC is None or
            e.MEDIA_CN is None or
            e.MEDIA_CH is None or
            e.MEDIA_LC is None or
            e.MEDIA_MT is None or
            e.MEDIA_RED is None or
            e.TP_LOCALIZACAO_ESC is None or
            e.TP_DEPENDENCIA_ADM_ESC is None
        ):
            continue

        # Dependência administrativa
        federal = 1 if e.TP_DEPENDENCIA_ADM_ESC == 1 else 0
        estadual = 1 if e.TP_DEPENDENCIA_ADM_ESC == 2 else 0
        municipal = 1 if e.TP_DEPENDENCIA_ADM_ESC == 3 else 0
        privada = 1 if e.TP_DEPENDENCIA_ADM_ESC == 4 else 0

        X.append([
            e.TP_LOCALIZACAO_ESC,
            federal,
            estadual,
            municipal,
            privada,
            e.MEDIA_CN,
            e.MEDIA_CH,
            e.MEDIA_LC,
            e.MEDIA_MT,
            e.MEDIA_RED,
            e.N
        ])
        escolas.append(e)

    X = np.array(X, dtype=float)

    scaler = StandardScaler()

    X = scaler.fit_transform(X)
    inercias = []

    for k in range(2,11):

        modelo = KMeans(
            n_clusters=k,
            random_state=42,
            n_init=20
        )

        modelo.fit(X)

        inercias.append(modelo.inertia_)

    plt.figure(figsize=(7,5))

    plt.plot(range(2,11), inercias, marker="o")

    plt.xlabel("Número de clusters")
    plt.ylabel("Inércia")

    plt.grid(True)

    plt.savefig("graficos/elbow.png", dpi=300)

    plt.close()


    #DEFINIR QUANTOS CLUSTERS
    k = 6

    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=20
    )

    clusters = kmeans.fit_predict(X)

    pca = PCA(n_components=2)

    X2 = pca.fit_transform(X)

    plt.figure(figsize=(8,6))

    plt.scatter(
        X2[:,0],
        X2[:,1],
        c=clusters,
        cmap="viridis",
        s=25
    )

    plt.xlabel("Primeira componente principal")
    plt.ylabel("Segunda componente principal")

    plt.title("Agrupamento das escolas (K-Means)")

    plt.colorbar(label="Cluster")

    plt.tight_layout()

    plt.savefig("graficos/kmeans.png", dpi=300)

    plt.close()     

    grupos = defaultdict(list)

    nomes = {
        1: "Federal",
        2: "Estadual",
        3: "Municipal",
        4: "Privada"
    }

    


    for escola, cluster in zip(escolas, clusters):
        grupos[cluster].append(escola)

    for cluster, lista in grupos.items():

        print(f"\nCluster {cluster}")
        print(f"Quantidade de escolas: {len(lista)}")

        print("N:",
              np.mean([e.N for e in lista]))

        print("Localização:",
              np.mean([e.TP_LOCALIZACAO_ESC for e in lista]))

        print("Dependência:")
        cont = Counter(e.TP_DEPENDENCIA_ADM_ESC for e in lista)
        print(cont)

        print("CN:",
              np.mean([e.MEDIA_CN for e in lista]))

        print("CH:",
              np.mean([e.MEDIA_CH for e in lista]))

        print("LC:",
              np.mean([e.MEDIA_LC for e in lista]))

        print("MT:",
              np.mean([e.MEDIA_MT for e in lista]))

        print("Redação:",
              np.mean([e.MEDIA_RED for e in lista]))


#notas = defaultdict(list)
#analise_raca(notas)
#analise_genero(notas)
#analise_estado_civil(notas)
#bloxpot_local()

#escolas = agregar_por_escola()
#salvar_escolas()


kmeans_escolas()
