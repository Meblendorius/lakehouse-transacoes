"""Testes do gerador de dados sintéticos."""

import csv
import random
import re
import sys

import pytest

from synthetic import gerador


@pytest.fixture
def rng():
    return random.Random(42)


def digitos_cpf_validos(cpf: str) -> bool:
    numeros = [int(d) for d in re.sub(r"\D", "", cpf)]
    for tamanho in (9, 10):
        soma = sum(d * p for d, p in zip(numeros, range(tamanho + 1, 1, -1)))
        resto = (soma * 10) % 11
        if (0 if resto == 10 else resto) != numeros[tamanho]:
            return False
    return True


def test_cpf_tem_formato_e_digitos_validos(rng):
    for _ in range(50):
        cpf = gerador.cpf_ficticio(rng)
        assert re.fullmatch(r"\d{3}\.\d{3}\.\d{3}-\d{2}", cpf)
        assert digitos_cpf_validos(cpf)


def test_toda_conta_aponta_para_um_cliente(rng):
    clientes = gerador.gerar_clientes(rng, 30)
    contas = gerador.gerar_contas(rng, clientes)
    ids_clientes = {c["cliente_id"] for c in clientes}
    assert contas
    assert all(conta["cliente_id"] in ids_clientes for conta in contas)


def test_transacoes_trazem_problemas_de_proposito(rng):
    clientes = gerador.gerar_clientes(rng, 30)
    contas = gerador.gerar_contas(rng, clientes)
    transacoes = gerador.gerar_transacoes(rng, contas, 500, taxa_problema=0.1)
    assert len(transacoes) >= 500
    ids = [t["transacao_id"] for t in transacoes]
    problemas = (
        len(ids) - len(set(ids))
        + sum(t["valor"] == "" for t in transacoes)
        + sum(t["data_hora"].startswith("2030") for t in transacoes)
    )
    assert problemas > 0


def test_mesma_semente_gera_os_mesmos_arquivos(tmp_path, monkeypatch):
    for pasta in ("a", "b"):
        monkeypatch.setattr(sys, "argv", ["gerador", "--clientes", "20",
                                          "--transacoes", "100",
                                          "--saida", str(tmp_path / pasta)])
        gerador.main()
    for nome in ("clientes.csv", "contas.csv", "transacoes.csv"):
        a = (tmp_path / "a" / nome).read_text(encoding="utf-8")
        b = (tmp_path / "b" / nome).read_text(encoding="utf-8")
        assert a == b
    with (tmp_path / "a" / "clientes.csv").open(encoding="utf-8") as f:
        assert len(list(csv.DictReader(f))) == 20
