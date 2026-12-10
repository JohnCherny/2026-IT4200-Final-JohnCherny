import json
import shutil
from pathlib import Path

from app import app

OUTPUT = Path("site")


def export(client, endpoint, filename):
    response = client.get(endpoint)

    if response.status_code != 200:
        raise RuntimeError(
            f"{endpoint}: HTTP {response.status_code}"
        )

    data = response.get_json()
    target = OUTPUT / "api" / filename
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(data, indent=2) + "\n",
        encoding="utf-8"
    )

    print(f"Exported {endpoint} -> {target}")
    return data


def main():
    OUTPUT.mkdir(exist_ok=True)
    shutil.copyfile("pages/index.html", OUTPUT / "index.html")

    with app.test_client() as client:
        export(client, "/", "endpoints.json")
        export(client, "/status", "status.json")

        pokemon = export(client, "/pokemon", "pokemon.json")
        export(client, "/pokemon/bug", "pokemon/bug.json")

        types = export(client, "/types", "types.json")
        areas = export(client, "/areas", "areas.json")

        for entry in pokemon["pokemon"]:
            pokemon_id = entry["id"]
            name = entry["name"].lower()

            export(
                client,
                f"/pokemon/{pokemon_id}",
                f"pokemon/{pokemon_id}.json"
            )

            export(
                client,
                f"/pokemon/name/{name}",
                f"pokemon/name/{name}.json"
            )

            export(
                client,
                f"/pokemon/{pokemon_id}/stats",
                f"pokemon/{pokemon_id}/stats.json"
            )

            export(
                client,
                f"/pokemon/{pokemon_id}/evolution",
                f"pokemon/{pokemon_id}/evolution.json"
            )

        for pokemon_type in types["types"]:
            name = pokemon_type.lower()

            export(
                client,
                f"/pokemon?type={name}",
                f"pokemon/type/{name}.json"
            )

        for area in areas["areas"]:
            region = area["region"].lower()

            export(
                client,
                f"/areas/{region}",
                f"areas/{region}.json"
            )

    print("Static API export complete.")


if __name__ == "__main__":
    main()
