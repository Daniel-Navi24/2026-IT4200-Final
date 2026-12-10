provider "aws" {
  region = "us-east-1"
}

resource "aws_ecr_repository" "app" {
  name = "pokemon-api"
}

resource "aws_ecs_cluster" "main" {
  name = "pokemon-cluster"
}

resource "aws_ecs_task_definition" "app" {
  family                   = "pokemon-app"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([{
    name      = "pokemon-api"
    image     = "nginx" # placeholder
    essential = true
    portMappings = [{ containerPort = 8000 }]
  }])
}

resource "aws_ecs_task_definition" "app2" {
  family                   = "pokemon-app-2"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([{
    name      = "pokemon-api-2"
    image     = "nginx" # placeholder
    essential = true
    portMappings = [{ containerPort = 8000 }]
  }])
}
