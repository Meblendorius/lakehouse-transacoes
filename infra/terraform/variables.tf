variable "projeto_id" {
  description = "ID do projeto no Google Cloud."
  type        = string
}

variable "regiao" {
  description = "Região dos recursos."
  type        = string
  default     = "southamerica-east1"
}

variable "ambiente" {
  description = "Nome do ambiente, usado nos nomes dos recursos (ex.: dev)."
  type        = string
  default     = "dev"
}

variable "camadas" {
  description = "Camadas do lakehouse; cada uma ganha um dataset no BigQuery."
  type        = list(string)
  default     = ["bronze", "silver", "gold"]
}
