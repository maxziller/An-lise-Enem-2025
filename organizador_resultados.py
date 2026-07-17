import csv
from dataclasses import dataclass, field, asdict
from collections import defaultdict
import pickle
import pandas as pd

'''
@dataclass(slots=True)
class Escola:
    NU_SEQUENCIAL: str
    NU_ANO: str
    CO_ESCOLA: str
    CO_MUNICIPIO_ESC: str
    NO_MUNICIPIO_ESC: str
    CO_UF_ESC: str
    SG_UF_ESC: str
    TP_DEPENDENCIA_ADM_ESC: str
    TP_LOCALIZACAO_ESC: str
    TP_SIT_FUNC_ESC: str
    CO_MUNICIPIO_PROVA: str
    NO_MUNICIPIO_PROVA: str
    CO_UF_PROVA: str
    SG_UF_PROVA: str
    TP_PRESENCA_CN: str
    TP_PRESENCA_CH: str
    TP_PRESENCA_LC: str
    TP_PRESENCA_MT: str
    CO_PROVA_CN: str
    CO_PROVA_CH: str
    CO_PROVA_LC: str
    CO_PROVA_MT: str
    NU_NOTA_CN: str
    NU_NOTA_CH: str
    NU_NOTA_LC: str
    NU_NOTA_MT: str
    TX_RESPOSTAS_CN: str
    TX_RESPOSTAS_CH: str
    TX_RESPOSTAS_LC: str
    TX_RESPOSTAS_MT: str
    TP_LINGUA: str
    TX_GABARITO_CN: str
    TX_GABARITO_CH: str
    TX_GABARITO_LC: str
    TX_GABARITO_MT: str
    TP_STATUS_REDACAO: str
    NU_NOTA_COMP1: str
    NU_NOTA_COMP2: str
    NU_NOTA_COMP3: str
    NU_NOTA_COMP4: str
    NU_NOTA_COMP5: str
    NU_NOTA_REDACAO: str
    TP_STATUS_REDACAO_AV1: str
    NU_NOTA_AV1: str
    NU_NOTA_COMP1_AV1: str
    NU_NOTA_COMP2_AV1: str
    NU_NOTA_COMP3_AV1: str
    NU_NOTA_COMP4_AV1: str
    NU_NOTA_COMP5_AV1: str
    TP_STATUS_REDACAO_AV2: str
    NU_NOTA_AV2: str
    NU_NOTA_COMP1_AV2: str
    NU_NOTA_COMP2_AV2: str
    NU_NOTA_COMP3_AV2: str
    NU_NOTA_COMP4_AV2: str
    NU_NOTA_COMP5_AV2: str
    TP_STATUS_REDACAO_AV3: str
    NU_NOTA_AV3: str
    NU_NOTA_COMP1_AV3: str
    NU_NOTA_COMP2_AV3: str
    NU_NOTA_COMP3_AV3: str
    NU_NOTA_COMP4_AV3: str
    NU_NOTA_COMP5_AV3: str
    TP_STATUS_REDACAO_AV4: str
    NU_NOTA_AV4: str
    NU_NOTA_COMP1_AV4: str
    NU_NOTA_COMP2_AV4: str
    NU_NOTA_COMP3_AV4: str
    NU_NOTA_COMP4_AV4: str
    NU_NOTA_COMP5_AV4: str


def carregar_resultados(caminho_arquivo):
    registros = {}

    with open(caminho_arquivo, "r", encoding="cp1252", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")

        for linha in leitor:
            aluno = Escola(**linha)
            registros[aluno.NU_SEQUENCIAL] = aluno

    return registros
'''

@dataclass(slots=True)
class ResultadoEnem:
    NU_SEQUENCIAL: str
    CO_ESCOLA: str
    NO_MUNICIPIO_ESC: str
    SG_UF_ESC: str
    TP_LOCALIZACAO_ESC: str
    TP_SIT_FUNC_ESC: str
    TP_DEPENDENCIA_ADM_ESC: str

    TP_PRESENCA_CN: str
    TP_PRESENCA_CH: str
    TP_PRESENCA_LC: str
    TP_PRESENCA_MT: str

    #CO_PROVA_CN: str
    #CO_PROVA_CH: str
    #CO_PROVA_LC: str
    #CO_PROVA_MT: str

    NU_NOTA_CN: str
    NU_NOTA_CH: str
    NU_NOTA_LC: str
    NU_NOTA_MT: str
    
    TP_STATUS_REDACAO: str
    NU_NOTA_REDACAO: str

    def fez_todas_as_provas(self) -> bool:
        return (
            self.TP_PRESENCA_CN == "1" and
            self.TP_PRESENCA_CH == "1" and
            self.TP_PRESENCA_LC == "1" and
            self.TP_PRESENCA_MT == "1"
        )

def carregar_resultados(caminho_arquivo):
    registros = {}

    with open(caminho_arquivo, "r", encoding="cp1252", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")

        campos = ResultadoEnem.__annotations__.keys()

        for linha in leitor:
            dados = {campo: linha[campo] for campo in campos}
            resultado = ResultadoEnem(**dados)
            registros[resultado.NU_SEQUENCIAL] = resultado

    return registros

'''
@dataclass(slots=True)
class Participante:
    NU_INSCRICAO: str
    NU_ANO: str
    TP_FAIXA_ETARIA: str
    TP_SEXO: str
    TP_ESTADO_CIVIL: str
    TP_COR_RACA: str
    TP_NACIONALIDADE: str
    TP_ST_CONCLUSAO: str
    TP_ANO_CONCLUIU: str
    TP_ENSINO: str
    IN_TREINEIRO: str
    CO_MUNICIPIO_PROVA: str
    NO_MUNICIPIO_PROVA: str
    CO_UF_PROVA: str
    SG_UF_PROVA: str
    Q001: str
    Q002: str
    Q003: str
    Q004: str
    Q005: str
    Q006: str
    Q007: str
    Q008: str
    Q009: str
    Q010: str
    Q011: str
    Q012: str
    Q013: str
    Q014: str
    Q015: str
    Q016: str
    Q017: str
    Q018: str
    Q019: str
    Q020: str
    Q021: str
    Q022: str
    Q023: str


def carregar_participantes(caminho_arquivo):
    participantes = {}

    with open(caminho_arquivo, "r", encoding="cp1252", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")

        for linha in leitor:
            participante = Participante(**linha)
            participantes[participante.NU_INSCRICAO] = participante

    return participantes
'''

@dataclass
class Municipio:
    total_participantes: int = 0

    TP_FAIXA_ETARIA: defaultdict = field(default_factory=lambda: defaultdict(int))
    TP_SEXO: defaultdict = field(default_factory=lambda: defaultdict(int))
    TP_ESTADO_CIVIL: defaultdict = field(default_factory=lambda: defaultdict(int))
    TP_COR_RACA: defaultdict = field(default_factory=lambda: defaultdict(int))
    TP_NACIONALIDADE: defaultdict = field(default_factory=lambda: defaultdict(int))
    TP_ST_CONCLUSAO: defaultdict = field(default_factory=lambda: defaultdict(int))
    TP_ANO_CONCLUIU: defaultdict = field(default_factory=lambda: defaultdict(int))

    Q001: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q002: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q003: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q004: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q005: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q006: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q007: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q008: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q009: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q010: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q011: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q012: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q013: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q014: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q015: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q016: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q017: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q018: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q019: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q020: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q021: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q022: defaultdict = field(default_factory=lambda: defaultdict(int))
    Q023: defaultdict = field(default_factory=lambda: defaultdict(int))


def carregar_municipios(caminho):
    municipios = {}

    campos = [
        "TP_FAIXA_ETARIA", "TP_SEXO", "TP_ESTADO_CIVIL",
        "TP_COR_RACA", "TP_NACIONALIDADE", "TP_ST_CONCLUSAO",
        "TP_ANO_CONCLUIU",
        "Q001", "Q002", "Q003", "Q004", "Q005", "Q006",
        "Q007", "Q008", "Q009", "Q010", "Q011", "Q012",
        "Q013", "Q014", "Q015", "Q016", "Q017", "Q018",
        "Q019", "Q020", "Q021", "Q022", "Q023"
    ]

    with open(caminho, encoding="cp1252", newline="") as f:
        leitor = csv.DictReader(f, delimiter=";")

        for linha in leitor:

            chave = (
                linha["NO_MUNICIPIO_PROVA"],
                linha["SG_UF_PROVA"]
            )

            if chave not in municipios:
                municipios[chave] = Municipio()

            municipio = municipios[chave]
            municipio.total_participantes += 1

            for campo in campos:
                getattr(municipio, campo)[linha[campo]] += 1

    return municipios

def calcular_percentuais_municipios(municipios):
    campos = [
        "TP_FAIXA_ETARIA", "TP_SEXO", "TP_ESTADO_CIVIL",
        "TP_COR_RACA", "TP_NACIONALIDADE", "TP_ST_CONCLUSAO",
        "TP_ANO_CONCLUIU",
        "Q001", "Q002", "Q003", "Q004", "Q005", "Q006",
        "Q007", "Q008", "Q009", "Q010", "Q011", "Q012",
        "Q013", "Q014", "Q015", "Q016", "Q017", "Q018",
        "Q019", "Q020", "Q021", "Q022", "Q023"
    ]

    resultado = {}

    for chave, municipio in municipios.items():

        atributos = {}

        for campo in campos:

            respostas = getattr(municipio, campo)

            for resposta, quantidade in respostas.items():
                atributos[f"{campo}_{resposta}"] = (
                    quantidade / municipio.total_participantes
                )

        resultado[chave] = atributos

    return resultado

def imprimir_municipio(nome, uf, municipio):
    print(f"{nome} - {uf}")
    print(f"Total de participantes: {municipio.total_participantes}")

    for atributo in Municipio.__annotations__:
        if atributo == "total_participantes":
            continue

        print(f"\n{atributo}:")
        for resposta, quantidade in sorted(getattr(municipio, atributo).items()):
            print(f"   {resposta}: {quantidade}")


def calcular_media_nacional(municipios):
    brasil = Municipio()

    campos = Municipio.__annotations__.keys()

    for campo in campos:
        if campo == "total_participantes":
            continue

        destino = getattr(brasil, campo)

        for municipio in municipios.values():
            origem = getattr(municipio, campo)

            for resposta, quantidade in origem.items():
                destino[resposta] += quantidade

    return brasil

def imprimir_distribuicoes(municipio):
    for atributo in Municipio.__annotations__:
        if atributo == "total_participantes":
            continue

        print(f"\n=== {atributo} ===")

        distribuicao = getattr(municipio, atributo)

        total = sum(distribuicao.values())

        for resposta, quantidade in sorted(distribuicao.items()):
            percentual = 100 * quantidade / total
            print(f"{resposta:>3}: {quantidade:>8} ({percentual:6.2f}%)")

def salvar_municipios(municipios, arquivo):
    with open(arquivo, "wb") as f:
        pickle.dump(municipios, f, protocol=pickle.HIGHEST_PROTOCOL)

def carregar_municipios_salvos(arquivo):
    with open(arquivo, "rb") as f:
        return pickle.load(f)


def unir_bases(registros, municipios):
    
    tabela = []

    for registro in registros:

        linha = asdict(registro)

        chave = (
            registro.NO_MUNICIPIO_ESC,
            registro.SG_UF_ESC
        )

        if chave in municipios:
            linha.update(municipios[chave])

        tabela.append(linha)

    return tabela


def salvar_base_unificada(registros, municipios_pct, nome_arquivo):
    with open(nome_arquivo, "w", newline="", encoding="utf-8") as arquivo:

        escritor = None

        for registro in registros:

            linha = asdict(registro)

            chave = (
                registro.NO_MUNICIPIO_ESC,
                registro.SG_UF_ESC
            )

            if chave in municipios_pct:
                linha.update(municipios_pct[chave])

            # Escreve o cabeçalho apenas na primeira linha
            if escritor is None:
                escritor = csv.DictWriter(
                    arquivo,
                    fieldnames=linha.keys(),
                    delimiter=";"
                )
                escritor.writeheader()

            escritor.writerow(linha)

            
registros = carregar_resultados("RESULTADOS_2025.csv")

print(f"Foram carregados {len(registros)} registros das escolas.")

#participantes = carregar_participantes("PARTICIPANTES_2025.csv")

#print(f"Foram carregados {len(participantes)} participantes.")

#municipios = carregar_municipios("PARTICIPANTES_2025.csv")

#imprimir_municipio("Uberlândia", "MG", municipios[("Uberlândia", "MG")])

#salvar_municipios(municipios, "municipios_2025.pkl")

municipios = carregar_municipios_salvos("municipios_2025.pkl")

brasil = calcular_media_nacional(municipios)

#imprimir_distribuicoes(brasil)

participantes_presentes = [
    r for r in registros.values()
    if r.fez_todas_as_provas()
]

municipios_pct = calcular_percentuais_municipios(municipios)

salvar_base_unificada(
    participantes_presentes,
    municipios_pct,
    "base_unificada.csv"
)

