variable "frontend_port" {
  type    = number
  default = 18080
}

resource "docker_image" "frontend" {
  name = "it4200-pokemon-frontend:terraform"

  build {
    context = abspath("${path.module}/../frontend")
  }

  triggers = {
    source = sha256(join("", [
      for file in ["Dockerfile", "default.conf", "index.html"] :
      filesha256("${path.module}/../frontend/${file}")
    ]))
  }
}

resource "docker_container" "frontend" {
  name    = "it4200-final-frontend"
  image   = docker_image.frontend.image_id
  restart = "unless-stopped"

  depends_on = [docker_container.pokemon_api]

  networks_advanced {
    name = docker_network.app_network.name
  }

  ports {
    internal = 80
    external = var.frontend_port
    ip       = "127.0.0.1"
  }
}

output "frontend_url" {
  value = "http://localhost:${var.frontend_port}"
}
