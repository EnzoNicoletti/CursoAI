#!/usr/bin/env python3
"""
relatorio.py

Lê um arquivo CSV de produção têxtil, limpa/valida os dados e gera um
relatório de produção por máquina e por turno no terminal.

Uso:
    python relatorio.py
    python relatorio.py caminho/para/producao_textil.csv
"""

from __future__ import annotations

import sys
import unicodedata
from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd


ARQUIVO_PADRAO = "producao_textil.csv"

COLUNAS_REQUERIDAS = {
    "id_maquina",
    "turno",
    "pecas_produzidas",
    "data",
}


def normalizar_texto(texto: str) -> str:
    """Remove acentos, padroniza para minúsculas e troca espaços por underscore."""
    texto = unicodedata.normalize("NFKD", str(texto))
    texto = "".join(ch for ch in texto if not unicodedata.combining(ch))
    texto = texto.strip().lower()
    texto = texto.replace(" ", "_")
    texto = texto.replace("-", "_")
    texto = "".join(ch for ch in texto if ch.isalnum() or ch == "_")
    while "__" in texto:
        texto = texto.replace("__", "_")
    return texto.strip("_")


def padronizar_colunas(df: pd.DataFrame) -> pd.DataFrame:
    """Padroniza os nomes das colunas para facilitar o processamento."""
    df = df.copy()
    df.columns = [normalizar_texto(coluna) for coluna in df.columns]
    return df


def localizar_arquivo(caminho_recebido: str | None) -> Path:
    """Define e valida o caminho do CSV."""
    if caminho_recebido:
        caminho = Path(caminho_recebido)
    else:
        caminho = Path(ARQUIVO_PADRAO)

    if not caminho.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: '{caminho}'. Verifique o nome e o caminho informado."
        )

    if not caminho.is_file():
        raise IsADirectoryError(
            f"O caminho informado não aponta para um arquivo válido: '{caminho}'."
        )

    return caminho


def ler_csv(caminho: Path) -> pd.DataFrame:
    """Lê o CSV com tratamento de erros amigável."""
    try:
        return pd.read_csv(caminho)
    except UnicodeDecodeError as exc:
        raise ValueError(
            "Não foi possível ler o arquivo por problema de codificação de texto."
        ) from exc
    except pd.errors.EmptyDataError as exc:
        raise ValueError("O arquivo CSV está vazio.") from exc
    except pd.errors.ParserError as exc:
        raise ValueError("O arquivo CSV está malformado ou possui separadores inconsistentes.") from exc
    except OSError as exc:
        raise OSError("Não foi possível abrir o arquivo CSV.") from exc


def validar_colunas(df: pd.DataFrame) -> None:
    """Garante a presença das colunas obrigatórias."""
    faltantes = COLUNAS_REQUERIDAS - set(df.columns)
    if faltantes:
        faltantes_txt = ", ".join(sorted(faltantes))
        raise ValueError(
            "Colunas obrigatórias ausentes após a padronização: "
            f"{faltantes_txt}. "
            "Verifique se o CSV contém id_maquina, turno, pecas_produzidas e data."
        )


def limpar_e_validar_dados(df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, int]]:
    """
    Limpa e valida os dados:
    - remove linhas totalmente vazias
    - trata valores ausentes
    - converte peças produzidas para numérico
    - converte data para datetime
    - remove registros inválidos
    """
    df = df.copy()
    estatisticas = {
        "linhas_originais": len(df),
        "linhas_removidas_ausentes": 0,
        "linhas_removidas_pecas_invalidas": 0,
        "linhas_removidas_data_invalida": 0,
        "linhas_finais": 0,
    }

    # Padroniza strings nas colunas textuais
    for coluna in ["id_maquina", "turno", "data"]:
        if coluna in df.columns:
            df[coluna] = df[coluna].astype("string").str.strip()

    # Remove linhas com campos essenciais ausentes
    essenciais = ["id_maquina", "turno", "pecas_produzidas", "data"]
    antes = len(df)
    df = df.dropna(subset=essenciais)
    estatisticas["linhas_removidas_ausentes"] = antes - len(df)

    # Converte peças produzidas para numérico
    df["pecas_produzidas"] = pd.to_numeric(df["pecas_produzidas"], errors="coerce")
    invalidas_pecas = df["pecas_produzidas"].isna().sum()
    if invalidas_pecas:
        df = df.dropna(subset=["pecas_produzidas"])
    estatisticas["linhas_removidas_pecas_invalidas"] = int(invalidas_pecas)

    # Converte data para datetime
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    invalidas_data = df["data"].isna().sum()
    if invalidas_data:
        df = df.dropna(subset=["data"])
    estatisticas["linhas_removidas_data_invalida"] = int(invalidas_data)

    # Ajusta tipo final das peças para inteiro, se possível
    df["pecas_produzidas"] = df["pecas_produzidas"].astype(int)

    # Remove duplicatas exatas, se houver
    df = df.drop_duplicates().reset_index(drop=True)

    estatisticas["linhas_finais"] = len(df)
    return df, estatisticas


def gerar_relatorio(df: pd.DataFrame) -> None:
    """Exibe o relatório organizado no terminal."""
    total_geral = int(df["pecas_produzidas"].sum())

    producao_maquina = (
        df.groupby("id_maquina", as_index=False)["pecas_produzidas"]
        .sum()
        .sort_values("pecas_produzidas", ascending=False)
    )

    producao_maquina_turno = (
        df.groupby(["id_maquina", "turno"], as_index=False)["pecas_produzidas"]
        .sum()
        .sort_values(["id_maquina", "turno"])
    )

    data_inicio = df["data"].min().date()
    data_fim = df["data"].max().date()

    print("\n" + "=" * 72)
    print("RELATÓRIO DE PRODUÇÃO TÊXTIL")
    print("=" * 72)
    print(f"Período analisado: {data_inicio} a {data_fim}")
    print(f"Registros válidos: {len(df)}")
    print(f"Produção total geral: {total_geral} peças")
    print("=" * 72)

    print("\nPRODUÇÃO TOTAL POR MÁQUINA")
    print("-" * 72)
    print(producao_maquina.to_string(index=False))

    print("\nPRODUÇÃO POR MÁQUINA E TURNO")
    print("-" * 72)
    print(producao_maquina_turno.to_string(index=False))

    print("\n" + "=" * 72)


def executar(caminho_csv: str | None = None) -> int:
    """Fluxo principal do programa."""
    try:
        caminho = localizar_arquivo(caminho_csv)
        df = ler_csv(caminho)
        df = padronizar_colunas(df)
        validar_colunas(df)
        df_limpo, stats = limpar_e_validar_dados(df)

        if df_limpo.empty:
            print("Nenhum dado válido foi encontrado após a limpeza do arquivo.")
            return 1

        gerar_relatorio(df_limpo)

        print("\nResumo da limpeza de dados")
        print("-" * 72)
        print(f"Linhas originais: {stats['linhas_originais']}")
        print(f"Linhas removidas por ausência de dados: {stats['linhas_removidas_ausentes']}")
        print(f"Linhas removidas por peças inválidas: {stats['linhas_removidas_pecas_invalidas']}")
        print(f"Linhas removidas por data inválida: {stats['linhas_removidas_data_invalida']}")
        print(f"Linhas finais analisadas: {stats['linhas_finais']}")

        return 0

    except FileNotFoundError as exc:
        print(f"Erro: {exc}")
        return 1
    except IsADirectoryError as exc:
        print(f"Erro: {exc}")
        return 1
    except ValueError as exc:
        print(f"Erro: {exc}")
        return 1
    except OSError as exc:
        print(f"Erro: {exc}")
        return 1
    except Exception as exc:
        print(f"Ocorreu um erro inesperado durante o processamento: {exc}")
        return 1


def main() -> None:
    caminho_csv = sys.argv[1] if len(sys.argv) > 1 else None
    raise SystemExit(executar(caminho_csv))


if __name__ == "__main__":
    main()
