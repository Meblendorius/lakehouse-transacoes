output "bucket_landing" {
  description = "Nome do bucket de landing."
  value       = google_storage_bucket.landing.name
}

output "datasets" {
  description = "Datasets criados por camada."
  value       = { for camada, ds in google_bigquery_dataset.camada : camada => ds.dataset_id }
}
