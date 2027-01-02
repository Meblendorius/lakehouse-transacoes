# Lakehouse de transações financeiras

> Rascunho. Projeto de portfólio para vaga sênior de engenharia de dados (bancos e fintechs).

## Objetivo

Construir um lakehouse que recebe transações financeiras sintéticas, organiza os dados em
camadas e entrega tabelas prontas para análise, com qualidade, privacidade e infraestrutura
versionadas.

## Arquitetura (medallion)

| Camada | O que guarda |
|--------|--------------|
| Bronze | Dados brutos como chegam da ingestão, sem transformação |
| Silver | Dados limpos, tipados e deduplicados; dimensões com histórico (SCD2) |
| Gold   | Tabelas de negócio para consumo (ex.: saldo diário, gastos por categoria) |

## Temas que o projeto cobre

- **Modelagem medallion** das transações, contas e clientes.
- **SCD tipo 2** nas dimensões que mudam com o tempo (ex.: endereço, limite do cliente).
- **Qualidade de dados**: regras e testes que barram dados ruins entre as camadas.
- **LGPD**: mascaramento e controle de acesso a dados pessoais.
- **CI/CD**: testes e checagens rodando a cada PR.
- **Terraform**: infraestrutura descrita como código.

## Estrutura de pastas

```
data/synthetic/      dados sintéticos de exemplo
src/synthetic/       gerador dos dados sintéticos
src/ingestion/       carga para a bronze
src/bronze/          tabelas brutas
src/silver/          limpeza, SCD2, regras de qualidade
src/gold/            tabelas de negócio
tests/               testes automatizados
infra/terraform/     infraestrutura
docs/                diagramas e decisões (ver docs/arquitetura.md)
validacao/           validação semanal do que o Thiago deve fazer
.github/workflows/   CI
```

## Como rodar

```
pip install -r requirements-dev.txt
python src/synthetic/gerador.py   # gera os CSVs em data/synthetic/
pytest                            # roda os testes
```

## Status

Estrutura inicial. Próximos passos no [BACKLOG.md](BACKLOG.md).
