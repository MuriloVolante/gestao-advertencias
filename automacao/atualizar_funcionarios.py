import configparser
import csv
import os
import sys
import time
import unicodedata
from datetime import datetime

PASTA = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(PASTA, "config.ini")
QUERY = os.path.join(PASTA, "funcionarios.sql")
LOG = os.path.join(PASTA, "atualizacao.log")
ARQUIVO = "funcionarios.csv"
COLUNAS = ["CHAPA", "EMPRESA", "NOME", "SETOR", "FUNCAO", "FILIAL"]


class Erro(Exception):
    pass


def log(msg):
    linha = f"{datetime.now():%d/%m/%Y %H:%M:%S}  {msg}"
    print(linha)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(linha + "\n")


def chave(nome):
    s = unicodedata.normalize("NFD", str(nome)).encode("ascii", "ignore").decode()
    return s.strip().upper()


def ler_query(caminho):
    if not os.path.isfile(caminho):
        raise Erro(f"Consulta não encontrada: {caminho}")
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin1"):
        try:
            with open(caminho, encoding=enc) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    raise Erro(f"Não foi possível ler {caminho}")


def texto(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def ler_config():
    cfg = configparser.RawConfigParser()
    if not cfg.read(CONFIG, encoding="utf-8"):
        raise Erro("config.ini não encontrado. Copie config.exemplo.ini para config.ini e preencha.")
    try:
        conexao = cfg.get("banco", "conexao").strip()
        destino = cfg.get("saida", "pasta").strip()
    except (configparser.NoSectionError, configparser.NoOptionError) as e:
        raise Erro(f"config.ini incompleto: {e}")
    if not os.path.isdir(destino):
        raise Erro(f"Pasta de saída não existe: {destino}")
    return conexao, destino


def consultar(conexao, query):
    import pyodbc
    try:
        conn = pyodbc.connect(conexao, timeout=30)
    except pyodbc.Error as e:
        raise Erro(f"Falha ao conectar no banco: {e}")
    try:
        cur = conn.cursor()
        cur.execute(query)
        if cur.description is None:
            raise Erro("A consulta não retornou colunas.")
        nomes = [chave(c[0]) for c in cur.description]
        linhas = cur.fetchall()
        cur.close()
    except pyodbc.Error as e:
        raise Erro(f"Falha ao executar a consulta: {e}")
    finally:
        conn.close()
    return nomes, linhas


def gravar(destino, registros):
    final = os.path.join(destino, ARQUIVO)
    temp = final + ".tmp"
    with open(temp, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(COLUNAS)
        w.writerows(registros)
    for tentativa in range(5):
        try:
            os.replace(temp, final)
            return final
        except PermissionError:
            time.sleep(1)
    os.remove(temp)
    raise Erro(f"{final} está bloqueado por outro programa. O arquivo anterior foi mantido.")


def main():
    conexao, destino = ler_config()
    query = ler_query(QUERY)
    nomes, linhas = consultar(conexao, query)

    faltando = [c for c in COLUNAS if c not in nomes]
    if faltando:
        raise Erro(f"A consulta precisa retornar as colunas {', '.join(COLUNAS)}. Faltando: {', '.join(faltando)}")
    idx = [nomes.index(c) for c in COLUNAS]

    registros, vistas, duplicadas, sem_chapa = [], set(), 0, 0
    for linha in linhas:
        r = [texto(linha[i]) for i in idx]
        if not r[0]:
            sem_chapa += 1
            continue
        if r[0] in vistas:
            duplicadas += 1
            continue
        vistas.add(r[0])
        registros.append(r)

    if not registros:
        raise Erro("A consulta não retornou funcionários. O arquivo anterior foi mantido.")

    final = gravar(destino, registros)
    avisos = []
    if duplicadas:
        avisos.append(f"{duplicadas} chapa(s) repetida(s) ignorada(s), ficou a primeira")
    if sem_chapa:
        avisos.append(f"{sem_chapa} linha(s) sem chapa ignorada(s)")
    log(f"OK    {len(registros)} funcionários gravados em {final}" + (f"  ({'; '.join(avisos)})" if avisos else ""))


if __name__ == "__main__":
    try:
        main()
    except Erro as e:
        log(f"ERRO  {e}")
        sys.exit(1)
    except ImportError:
        log("ERRO  pyodbc não está instalado. Rode: py -m pip install pyodbc")
        sys.exit(1)
