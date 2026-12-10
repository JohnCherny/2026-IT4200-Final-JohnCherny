variable "api_port" {
  type    = number
  default = 18000
}

resource "docker_image" "pokemon_api" {
  name = "it4200-pokemon:terraform"

  build {
    context = abspath("${path.module}/..")
  }

  triggers = {
    source = sha256(join("", [
      for file in ["Dockerfile", ".dockerignore", "app.py", "areas.py", "requirements.txt"] :
      filesha256("${path.module}/../${file}")
    ]))
  }
}

resource "docker_container" "pokemon_api" {
  name    = "it4200-final-api"
  image   = docker_image.pokemon_api.image_id
  restart = "unless-stopped"

  networks_advanced {
    name = docker_network.app_network.name
  }

  ports {
    internal = 8000
    external = var.api_port
    ip       = "127.0.0.1"
  }
}

output "api_url" {
  value = "http://localhost:${var.api_port}"
}
