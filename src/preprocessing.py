import numpy as np
import pandas as pd
from src.config import CLASSIFICACAO, RACA, REGIAO_MAP, SEXO, SIM_NAO


def auditar_qualidade(df_raw: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Verifica dados ausentes, valores ignorados (código 9) e linhas duplicadas."""
    
    # 1. Conta valores vazios nativos (NaN) e calcula o percentual
    ausentes_nativos = pd.DataFrame({
        "n_ausentes": df_raw.isna().sum(),
        "pct_ausentes": (df_raw.isna().mean() * 100).round(2),
    })

    # 2. Conta quantos registros usaram o código 9 ("Ignorado") nas colunas categóricas
    colunas_cod9 = ["cs_sexo", "cs_raca", "hiv", "ist_ativa"]
    ausentes_cod9 = pd.DataFrame(
        {
            "n_ignorado_cod9": [(df_raw[col] == 9).sum() for col in colunas_cod9],
            "pct_ignorado_cod9": [round((df_raw[col] == 9).mean() * 100, 2) for col in colunas_cod9],
        },
        index=colunas_cod9,
    )

    # 3. Verifica duplicidades sob três critérios diferentes
    duplicidades = pd.DataFrame({
        "criterio": [
            "Exatas (todas as colunas iguais)",
            "Clínicas (sem considerar ano_arquivo)",
            "Chave demográfica e temporal",
        ],
        "quantidade": [
            df_raw.duplicated().sum(),
            df_raw.drop(columns=["ano_arquivo"]).duplicated().sum(),
            df_raw.duplicated(
                subset=["dt_notificao", "dt_sin_pri", "sg_uf", "nu_idade_n", "cs_sexo", "cs_raca", "classi_fin"]
            ).sum(),
        ],
    })

    return {
        "ausentes_nativos": ausentes_nativos,
        "ausentes_cod9": ausentes_cod9,
        "duplicidades": duplicidades,
    }


def _limpar_sintomas(texto):
    """Padroniza letras maiúsculas e remove sintomas repetidos na mesma linha."""
    if pd.isna(texto):
        return np.nan
    
    # Separa por vírgula, tira espaços extras e deixa em maiúsculo
    itens = [s.strip().upper() for s in str(texto).split(",") if s.strip()]
    
    # Remove repetições mantendo a ordem original (ex: "FEBRE, FEBRE" -> "FEBRE")
    unicos = list(dict.fromkeys(itens))
    
    return ", ".join(unicos) if unicos else np.nan


def padronizar_dados(df_raw: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicatas exatas, corrige tipos/outliers e aplica os dicionários."""
    
    # Remove as 56 linhas 100% idênticas
    df = df_raw.drop_duplicates().copy()

    # Padroniza siglas dos estados (tira espaços, deixa maiúsculo e converte textos 'NAN' em vazio real)
    df["sg_uf"] = (
        df["sg_uf"]
        .astype(str)
        .str.strip()
        .str.upper()
        .replace({"NAN": np.nan, "NONE": np.nan, "": np.nan})
    )

    # Garante que as datas estejam no formato datetime do Pandas
    df["dt_notificao"] = pd.to_datetime(df["dt_notificao"], errors="coerce")
    df["dt_sin_pri"] = pd.to_datetime(df["dt_sin_pri"], errors="coerce")

    # Transforma idades impossíveis (< 0 ou > 120 anos) em vazio (NaN)
    df["idade_limpa"] = df["nu_idade_n"].where(
        (df["nu_idade_n"] >= 0) & (df["nu_idade_n"] <= 120), np.nan
    )

    # Limpa o texto da coluna de sintomas
    df["sintoma_limpo"] = df["sintoma"].apply(_limpar_sintomas)

    # Traduz os códigos numéricos usando os dicionários do config.py
    df["classi_desc"] = df["classi_fin"].map(CLASSIFICACAO)
    df["sexo_desc"] = df["cs_sexo"].map(SEXO)
    df["raca_desc"] = df["cs_raca"].map(RACA)
    df["hiv_desc"] = df["hiv"].map(SIM_NAO)
    df["ist_desc"] = df["ist_ativa"].map(SIM_NAO)
    df["regiao"] = df["sg_uf"].map(REGIAO_MAP).fillna("Ignorado")

    # Cria faixas etárias epidemiológicas
    limites = [-1, 11, 17, 29, 39, 49, 59, 120]
    rotulos = ["0-11", "12-17", "18-29", "30-39", "40-49", "50-59", "60+"]
    df["faixa_etaria"] = pd.cut(df["idade_limpa"], bins=limites, labels=rotulos)

    return df