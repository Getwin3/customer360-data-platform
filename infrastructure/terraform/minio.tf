provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "customer360_lakehouse" {

  bucket = "customer360-lakehouse-platform"

  versioning {
    enabled = true
  }

  server_side_encryption_configuration {

    rule {
      apply_server_side_encryption_by_default {
        sse_algorithm = "AES256"
      }
    }

  }

  lifecycle_rule {

    id = "bronze_cleanup"

    enabled = true

    prefix = "bronze/"

    expiration {
      days = 90
    }

  }

  tags = {
    project = "customer360"
    environment = "data-platform"
  }

}