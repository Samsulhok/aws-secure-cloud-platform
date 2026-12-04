
variable "aws_region" {
  description = "AWS region for deploying the infrastructure"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}

variable "project_name" {
  description = "Name of the cloud platform project"
  type        = string
  default     = "aws-secure-cloud-platform"
}
