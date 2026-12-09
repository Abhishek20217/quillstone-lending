terraform {
  backend "s3" {
    bucket       = "quillstone-abhi-tfstate"
    key          = "quill/terraform.tfstate"
    region       = "eu-north-1"
    use_lockfile = true
  }
}
