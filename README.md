# IT4200 Final

A Flask API for Pokemon data, battles, evolutions, regions and towns.

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Run the app

    python app.py

API: http://localhost:8000

## Run tests

    python -m pytest -v

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Welcome message and endpoints |
| GET | `/status` | Application status |
| GET | `/pokemon` | All Pokemon |
| GET | `/pokemon?type=fire` | Filter Pokemon by type |
| GET | `/pokemon/bug` | Bug type Pokemon |
| GET | `/pokemon/<id>` | Find Pokemon by ID |
| GET | `/pokemon/name/<name>` | Find Pokemon by name |
| GET | `/pokemon/<id>/evolution` | Evolution chain |
| GET | `/pokemon/<id>/stats` | Pokemon stats |
| GET | `/types` | Pokemon types |
| GET | `/areas` | Regions and towns |
| GET | `/areas/<region>` | Find a region |
| GET | `/random` | Random Pokemon |
| GET | `/battle?first=<id>&second=<id>` | Battle two Pokemon |
| POST | `/pokemon` | Add a Pokemon |

## Final Exam Tasks

### Task 1 - Merge Conflict

- Created two branches: `docs/regions` and `docs/battle`.
- Changed the same line in the README on both branches.
- Merged both branches and resolved the conflict by combining the descriptions.

### Task 2 - Semantic Versioning

- Tagged the original application as `v1.0.0`.
- Fixed secondary type filtering, case-sensitive name searches and the broken Bug endpoint.
- Tagged the bug fixes as `v1.0.1`.
- All 34 original tests passed after the fixes.

### Task 3 - More Semantic Versioning

- Added a `/status` endpoint and a test for it.
- Tagged the new feature as `v1.1.0`.
- Pushed all version tags to GitHub.

### Task 4 - Unit Tests

- The original test results were 32 passed and 2 failed.
- Fixed both failing tests by correcting the application code.
- Restored test coverage for the Bug endpoint.
- Added tests for type filtering, ID lookup and stat calculations.
- Increased the test count from 34 to 40.
- All 40 tests passed locally.

### Task 5 - GitHub Workflow

- Created `python-ci.yml` using GitHub Actions.
- Runs on pushes and pull requests to main.
- Installs dependencies, checks Python syntax and runs pytest.

### Task 6 - Update GitHub Workflow

- Updated the workflow to test Python 3.13 and 3.14.
- Added pip caching and a 10-minute timeout.
- Added downloadable XML test reports.
- Both Python versions run independently.

### Task 7 - Dockerfile

- Created a Dockerfile using Python 3.14 slim.
- Added a .dockerignore file.
- Configured the container to run as a non-root user.
- Added a health check using /status.
- Built the image and tested the running container.
- Verified the status and Pokemon lookup endpoints.

Build and run:

    docker build -t it4200-pokemon .
    docker run --rm -p 8000:8000 it4200-pokemon

### Task 8 - Terraform

- Created a Terraform configuration using the Docker provider.
- Created a Docker bridge network for the applications.
- Ran terraform init, fmt, validate, plan and apply.
- Added Terraform state files to .gitignore.

### Task 9 - Terraform Run Our App

- Used Terraform to build the Pokemon API image and start the container.
- Connected the API to the Docker network.
- Added a port variable and URL output.
- Tested the status and Pokemon lookup endpoints.

API: http://localhost:18000

### Task 10 - Terraform Run Two Apps

- Created a Pokemon web frontend using HTML, JavaScript and NGINX.
- Added a second Dockerfile for the frontend.
- Used Terraform to deploy both applications.
- Connected the frontend to the API using an NGINX reverse proxy.
- Tested both containers and communication between them.

API: http://localhost:18000

Frontend: http://localhost:18080

## Terraform Deployment

    terraform -chdir=terraform init
    terraform -chdir=terraform validate
    terraform -chdir=terraform plan
    terraform -chdir=terraform apply
    terraform -chdir=terraform output

To remove the containers and network:

    terraform -chdir=terraform destroy

### Additional Improvement - GitHub Pages

- Created a Python script to export API responses as JSON.
- Generated 227 JSON files from the Flask API.
- Built a web interface for searches, filters, stats, evolutions and battles.
- Added a GitHub Actions workflow to build and deploy the website.
- Verified the generated JSON files and all 40 unit tests.
- The public website uses read-only data.

Website: https://johncherny.github.io/2026-IT4200-Final-JohnCherny/

Run locally:

    python -m scripts.export_api
    python -m http.server 8080 --directory site
