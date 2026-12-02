import os

# Caminhos dos arquivos
PASTA_BRUTOS = "data/raw"
ARQUIVO_CONSOLIDADO = "data/processed/mpox_dados.xlsx"
ARQUIVO_LIMPO = "data/processed/mpox_limpo.parquet"
PASTA_TABELAS = "outputs/tables"
PASTA_GRAFICOS = "outputs/figures"

# Cria as pastas de saída automaticamente se não existirem
for pasta in ["data/processed", PASTA_TABELAS, PASTA_GRAFICOS]:
    os.makedirs(pasta, exist_ok=True)

# Dicionários de tradução (Códigos -> Textos)
CLASSIFICACAO = {
    1: "Confirmado",
    2: "Descartado",
    3: "Provável",
    4: "Suspeito/Em investigação",
    5: "Perda de seguimento",
    6: "Inconclusivo",
    8: "Ignorado/Outro",
}

SEXO = {
    1: "Masculino",
    2: "Feminino",
    3: "Intersexo",
    9: "Ignorado",
}

RACA = {
    1: "Branca",
    2: "Preta",
    3: "Amarela",
    4: "Parda",
    5: "Indígena",
    9: "Ignorado",
}

SIM_NAO = {
    1: "Sim",
    2: "Não",
    9: "Ignorado",
}

# Agrupamento de Estados por Região
ESTADOS_POR_REGIAO = {
    "Sudeste": ["SP", "RJ", "MG", "ES"],
    "Sul": ["PR", "SC", "RS"],
    "Nordeste": ["BA", "PE", "CE", "PB", "RN", "MA", "AL", "SE", "PI"],
    "Centro-Oeste": ["GO", "DF", "MS", "MT"],
    "Norte": ["AM", "PA", "RO", "TO", "AC", "RR", "AP"],
}

REGIAO_MAP = {}

# 1. Percorre cada região e sua lista de estados
for regiao, lista_ufs in ESTADOS_POR_REGIAO.items():
    # 2. Percorre cada estado dentro dessa lista
    for uf in lista_ufs:
        # 3. Salva no novo dicionário invertido (Estado -> Região)
        REGIAO_MAP[uf] = regiao