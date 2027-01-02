# Validação da semana 2026-53 (28/12 a 03/01)

Responda sem pedir ajuda ao Claude. Vale consultar o código do repositório e a documentação
oficial. Escreva as respostas embaixo de cada pergunta e faça commit neste branch até domingo;
no domingo o Claude comenta no PR o que ficou errado ou raso, com dicas, sem dar a solução.

## Perguntas

**1.** Em `gerar_transacoes`, a transação duplicada é uma cópia exata da original, com o mesmo
`transacao_id`. Como você detectaria essa duplicata na silver? E se a cópia chegasse com
`data_hora` diferente, sua regra ainda funcionaria? O que você usaria como chave?

Resposta:


**2.** No cálculo do dígito verificador do CPF (`cpf_ficticio`), por que o resto 10 vira 0?
Quais pesos são usados no primeiro e no segundo dígito, e por que o segundo dígito depende
do primeiro?

Resposta:


**3.** Hoje cada cliente tem no máximo uma linha em `clientes_alteracoes.csv`. Se houvesse
várias mudanças para o mesmo cliente, inclusive duas no mesmo dia, o que sua SCD2 precisaria
garantir sobre ordem, vigência (`data_inicio`/`data_fim`) e a flag de registro atual?

Resposta:


**4.** O workflow `testes.yml` roda em `push` para `claude/**` e também em `pull_request`.
Por que cada commit deste branch gera duas execuções? Qual mudança evitaria a repetição, e
que risco essa mudança traria?

Resposta:


**5.** Em `infra/terraform/main.tf`, os datasets usam `for_each = toset(var.camadas)`. Se você
tirasse `"silver"` da lista, o que o Terraform faria com os datasets? E se fosse
`count = length(var.camadas)`? Explique a diferença pelo endereço de cada recurso no estado.

Resposta:


## Exercício para refazer sozinho

Sem abrir `gerador.py`, escreva em `src/validacao/cpf.py` uma função
`cpf_valido(cpf: str) -> bool` que aceite CPF com ou sem pontuação e confira os dois dígitos
verificadores. Depois escreva em `tests/test_cpf.py` pelo menos três testes com pytest:
um CPF válido, um com o último dígito trocado e um com todos os dígitos iguais
(ex.: `111.111.111-11`). Pense no último caso: o algoritmo sozinho o rejeita? Rode `pytest`
e confira que o CI passa.

## Explicação Feynman (PT e EN)

Tema: por que o gerador usa `random.Random(semente)` em vez de `random.seed()` global, e
como isso garante que o CI e a sua máquina gerem exatamente os mesmos arquivos.

Explique como se fosse para alguém que nunca programou, em até 5 frases em português e
depois em até 5 frases em inglês. Se travar em alguma parte, esse é o ponto para estudar.

Em português:


In English:

