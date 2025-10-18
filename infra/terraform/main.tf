provider "aws" { region = "us-east-1" }

resource "aws_ecs_cluster" "prodigy_cluster" { name = "prodigy-ai-cluster" }

resource "aws_ecs_task_definition" "prodigy_task" {
  family                   = "prodigy-ai-task"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "1024"
  memory                   = "2048"

  container_definitions = jsonencode([
    {
      name      = "api"
      image     = "YOUR_DOCKERHUB/prodigy_ai:latest"
      cpu       = 512
      memory    = 1024
      essential = true
      portMappings = [{ containerPort = 8000, hostPort = 8000 }]
      environment = [
        { name = "OPENAI_API_KEY", value = var.OPENAI_API_KEY },
        { name = "STRIPE_API_KEY", value = var.STRIPE_API_KEY }
      ]
    },
    {
      name      = "dashboard"
      image     = "YOUR_DOCKERHUB/prodigy_ai:latest"
      cpu       = 512
      memory    = 1024
      essential = true
      portMappings = [{ containerPort = 8501, hostPort = 8501 }]
      environment = [{ name = "OPENAI_API_KEY", value = var.OPENAI_API_KEY }]
    }
  ])
}

resource "aws_ecs_service" "prodigy_service" {
  name            = "prodigy-ai-service"
  cluster         = aws_ecs_cluster.prodigy_cluster.id
  task_definition = aws_ecs_task_definition.prodigy_task.arn
  desired_count   = 1
  launch_type     = "FARGATE"

  network_configuration {
    subnets          = ["subnet-XXXXXXX"]
    security_groups  = ["sg-XXXXXXX"]
    assign_public_ip = true
  }
}
