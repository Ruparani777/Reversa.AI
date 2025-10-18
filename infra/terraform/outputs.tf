
output "api_url" {
  value = "http://${aws_ecs_service.prodigy_service.network_configuration[0].assign_public_ip}:8000"
}
output "dashboard_url" {
  value = "http://${aws_ecs_service.prodigy_service.network_configuration[0].assign_public_ip}:8501"
}

