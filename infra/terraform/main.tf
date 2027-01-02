locals {
  prefixo = "lakehouse-transacoes-${var.ambiente}"
  rotulos = {
    projeto  = "lakehouse-transacoes"
    ambiente = var.ambiente
  }
}

# Bucket onde chegam os arquivos brutos (landing da camada bronze).
resource "google_storage_bucket" "landing" {
  name                        = "${var.projeto_id}-${local.prefixo}-landing"
  location                    = var.regiao
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = var.ambiente == "dev"
  labels                      = local.rotulos

  versioning {
    enabled = true
  }

  lifecycle_rule {
    condition {
      age = 30
    }
    action {
      type          = "SetStorageClass"
      storage_class = "NEARLINE"
    }
  }
}

# Um dataset no BigQuery para cada camada do medallion.
resource "google_bigquery_dataset" "camada" {
  for_each = toset(var.camadas)

  dataset_id                 = "${each.value}_${var.ambiente}"
  location                   = var.regiao
  description                = "Camada ${each.value} do lakehouse de transações."
  labels                     = local.rotulos
  delete_contents_on_destroy = var.ambiente == "dev"
}
