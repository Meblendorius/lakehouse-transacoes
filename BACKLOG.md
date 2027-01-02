# Backlog

Cada item tem um dono:

- **[Claude]**: estrutura, dados sintéticos, testes, CI, Terraform básico e README.
- **[Thiago]**: modelagem medallion, SCD2, regras de qualidade e LGPD. Esses itens são para
  o Thiago fazer e aprender; o Claude não implementa.

## Fundação

- [x] [Claude] Estrutura de pastas e README inicial
- [x] [Claude] Gerador de dados sintéticos de transações, contas e clientes (src/synthetic/gerador.py)
- [x] [Claude] Configuração de testes (pytest) e primeiro teste de exemplo (tests/test_gerador.py)
- [x] [Claude] Pipeline de CI no GitHub Actions rodando os testes (.github/workflows/testes.yml)
- [x] [Claude] Terraform básico (bucket e datasets por camada, em infra/terraform)

## Modelagem

- [ ] [Thiago] Definir o modelo das camadas bronze, silver e gold
- [ ] [Thiago] Desenhar a dimensão de cliente com SCD2 (chaves, vigência, flag de atual)
- [ ] [Thiago] Implementar a carga incremental com SCD2 na silver

## Qualidade e privacidade

- [ ] [Thiago] Escrever as regras de qualidade entre bronze e silver
- [ ] [Thiago] Definir quais campos são dados pessoais e como mascarar (LGPD)

## Documentação

- [x] [Claude] Diagrama da arquitetura em docs/ (docs/arquitetura.md)
- [ ] [Thiago] Registrar trade-offs e estimativa de custo em docs/
