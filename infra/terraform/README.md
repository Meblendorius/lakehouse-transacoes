# Infraestrutura (Terraform)

Cria no Google Cloud um bucket de landing para os arquivos brutos e um dataset no
BigQuery para cada camada (bronze, silver, gold). O estado fica local por enquanto.

```
cp terraform.tfvars.example terraform.tfvars   # preencha o projeto
terraform init
terraform plan
```

O CI só roda `terraform fmt` e `terraform validate`, sem credenciais e sem criar nada.
