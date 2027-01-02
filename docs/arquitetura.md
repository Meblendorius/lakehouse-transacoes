# Arquitetura

Visão geral do fluxo de dados. Os nomes das tabelas da silver e da gold são provisórios:
a modelagem dessas camadas é item do Thiago no [BACKLOG](../BACKLOG.md).

```mermaid
flowchart LR
    G["Gerador de dados sintéticos<br/>src/synthetic/gerador.py"] -->|CSVs| L[("Bucket de landing<br/>Cloud Storage")]
    L -->|carga bruta| B[("bronze<br/>BigQuery")]
    B -->|limpeza, tipos, deduplicação<br/>regras de qualidade| S[("silver<br/>BigQuery")]
    S -->|dimensões com histórico SCD2<br/>mascaramento LGPD| S
    S -->|agregações de negócio| O[("gold<br/>BigQuery")]
    O --> C["Consumo<br/>análises e painéis"]

    subgraph Infra["Terraform (infra/terraform)"]
        L
        B
        S
        O
    end

    CI["GitHub Actions<br/>pytest + terraform validate"] -.->|a cada push e PR| G
```

## O que já existe

- Gerador de dados sintéticos com erros de propósito para as regras de qualidade.
- Testes com pytest e CI no GitHub Actions.
- Terraform com o bucket de landing e um dataset por camada.

## O que falta

- Carga da landing para a bronze.
- Modelagem e transformações da silver e da gold, SCD2, qualidade e LGPD (itens do Thiago).
