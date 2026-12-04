variable "project_name" {
  description = "Name of the AWS project"
  type        = string
}

variable "environment" {
  description = "Deployment environment"
  type        = string
}

variable "vpc_id" {
  description = "ID of the VPC where security groups will be created"
  type        = string
}

variable "app_port" {
  description = "Port used by the application running in ECS"
  type        = number
  default     = 8000
}

variable "db_port" {
  description = "Port used by PostgreSQL"
  type        = number
  default     = 5432
}

variable "alb_ingress_cidr" {
  description = "CIDR allowed to access the Application Load Balancer"
  type        = string
  default     = "0.0.0.0/0"
}