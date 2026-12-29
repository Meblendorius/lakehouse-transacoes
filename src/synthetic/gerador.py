"""Gerador de dados sintéticos para o lakehouse de transações.

Gera quatro CSVs em data/synthetic/ (ou na pasta passada em --saida):

- clientes.csv: cadastro com dados pessoais fictícios (nome, CPF, e-mail, cidade).
- clientes_alteracoes.csv: mudanças de cidade e de limite ao longo do tempo,
  matéria-prima para uma dimensão com histórico.
- contas.csv: contas ligadas aos clientes.
- transacoes.csv: transações das contas, com alguns problemas de propósito
  (duplicadas, valor vazio, data no futuro) para testar regras de qualidade.

Usa só a biblioteca padrão. A semente fixa faz o resultado ser sempre igual.
Uso: python src/synthetic/gerador.py --clientes 200 --transacoes 5000
"""

import argparse
import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

NOMES = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Fábio", "Gabriela", "Hugo",
         "Isabela", "João", "Larissa", "Marcos", "Natália", "Otávio", "Paula", "Rafael"]
SOBRENOMES = ["Silva", "Souza", "Oliveira", "Lima", "Pereira", "Costa", "Ribeiro",
              "Almeida", "Carvalho", "Gomes", "Martins", "Rocha"]
CIDADES = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba",
           "Porto Alegre", "Recife", "Salvador", "Fortaleza", "Brasília"]
CATEGORIAS = ["mercado", "restaurante", "transporte", "saude", "lazer",
              "educacao", "moradia", "transferencia"]
CANAIS = ["pix", "debito", "credito", "boleto", "ted"]
INICIO = date(2026, 1, 1)
FIM = date(2026, 12, 31)


def cpf_ficticio(rng: random.Random) -> str:
    """CPF com dígitos verificadores válidos, gerado ao acaso."""
    base = [rng.randint(0, 9) for _ in range(9)]
    for tamanho in (9, 10):
        soma = sum(d * p for d, p in zip(base, range(tamanho + 1, 1, -1)))
        resto = (soma * 10) % 11
        base.append(0 if resto == 10 else resto)
    n = "".join(map(str, base))
    return f"{n[:3]}.{n[3:6]}.{n[6:9]}-{n[9:]}"


def data_aleatoria(rng: random.Random, inicio: date, fim: date) -> date:
    return inicio + timedelta(days=rng.randint(0, (fim - inicio).days))


def gerar_clientes(rng, n):
    clientes = []
    for i in range(1, n + 1):
        nome = f"{rng.choice(NOMES)} {rng.choice(SOBRENOMES)}"
        usuario = nome.lower().replace(" ", ".")
        clientes.append({
            "cliente_id": i,
            "nome": nome,
            "cpf": cpf_ficticio(rng),
            "email": f"{usuario}{i}@exemplo.com.br",
            "cidade": rng.choice(CIDADES),
            "limite_credito": rng.choice([1000, 2500, 5000, 10000]),
            "data_cadastro": data_aleatoria(rng, INICIO, date(2026, 6, 30)).isoformat(),
        })
    return clientes


def gerar_alteracoes(rng, clientes, taxa=0.3):
    alteracoes = []
    for c in clientes:
        if rng.random() >= taxa:
            continue
        inicio = date.fromisoformat(c["data_cadastro"]) + timedelta(days=1)
        quando = data_aleatoria(rng, inicio, FIM)
        campo = rng.choice(["cidade", "limite_credito"])
        valor = rng.choice(CIDADES) if campo == "cidade" else c["limite_credito"] * 2
        alteracoes.append({"cliente_id": c["cliente_id"], "campo": campo,
                           "valor_novo": valor, "data_alteracao": quando.isoformat()})
    return sorted(alteracoes, key=lambda a: a["data_alteracao"])


def gerar_contas(rng, clientes):
    contas, conta_id = [], 1
    for c in clientes:
        for _ in range(rng.choice([1, 1, 1, 2])):
            contas.append({"conta_id": conta_id, "cliente_id": c["cliente_id"],
                           "tipo": rng.choice(["corrente", "poupanca"]),
                           "data_abertura": c["data_cadastro"]})
            conta_id += 1
    return contas


def gerar_transacoes(rng, contas, n, taxa_problema=0.02):
    transacoes = []
    for i in range(1, n + 1):
        conta = rng.choice(contas)
        abertura = date.fromisoformat(conta["data_abertura"])
        dia = data_aleatoria(rng, abertura, FIM)
        momento = datetime.combine(dia, datetime.min.time()) + timedelta(
            seconds=rng.randint(0, 86399))
        transacoes.append({
            "transacao_id": i, "conta_id": conta["conta_id"],
            "data_hora": momento.isoformat(), "valor": round(rng.uniform(5, 2000), 2),
            "tipo": rng.choice(["debito", "debito", "debito", "credito"]),
            "categoria": rng.choice(CATEGORIAS), "canal": rng.choice(CANAIS),
        })
    # Problemas de propósito, para as regras de qualidade pegarem.
    for t in rng.sample(transacoes, max(1, int(n * taxa_problema))):
        problema = rng.choice(["duplicada", "sem_valor", "futuro"])
        if problema == "duplicada":
            transacoes.append(dict(t))
        elif problema == "sem_valor":
            t["valor"] = ""
        else:
            t["data_hora"] = datetime(2030, 1, 1, 12).isoformat()
    return transacoes


def salvar(linhas, caminho: Path):
    with caminho.open("w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        escritor.writeheader()
        escritor.writerows(linhas)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--clientes", type=int, default=200)
    parser.add_argument("--transacoes", type=int, default=5000)
    parser.add_argument("--semente", type=int, default=42)
    parser.add_argument("--saida", default="data/synthetic")
    args = parser.parse_args()

    rng = random.Random(args.semente)
    saida = Path(args.saida)
    saida.mkdir(parents=True, exist_ok=True)
    clientes = gerar_clientes(rng, args.clientes)
    contas = gerar_contas(rng, clientes)
    arquivos = {
        "clientes.csv": clientes,
        "clientes_alteracoes.csv": gerar_alteracoes(rng, clientes),
        "contas.csv": contas,
        "transacoes.csv": gerar_transacoes(rng, contas, args.transacoes),
    }
    for nome, linhas in arquivos.items():
        salvar(linhas, saida / nome)
        print(f"{nome}: {len(linhas)} linhas")


if __name__ == "__main__":
    main()
