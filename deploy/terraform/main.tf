# Production hosting for Acme Shop on AWS: product images, the order database and the bastion host.

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-west-2"
}

variable "db_password" {
  type      = string
  sensitive = true
}

# Product images are served straight from the bucket.
resource "aws_s3_bucket" "product_images" {
  bucket = "acme-shop-product-images"
  acl    = "public-read"
}

resource "aws_security_group" "bastion" {
  name        = "acme-shop-bastion"
  description = "SSH to the bastion"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_db_instance" "orders" {
  identifier          = "acme-shop-orders"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  username            = "shop"
  password            = var.db_password
  publicly_accessible = true
  storage_encrypted   = false
  skip_final_snapshot = true
}
