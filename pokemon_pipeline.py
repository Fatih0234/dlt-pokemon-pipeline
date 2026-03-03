import json
from urllib.request import Request, urlopen

import dlt


def fetch_pokemon(limit: int = 20) -> list[dict]:
    request = Request(
        f"https://pokeapi.co/api/v2/pokemon?limit={limit}",
        headers={"User-Agent": "dlt-pokemon-pipeline/0.1"},
    )
    with urlopen(request) as response:
        payload = json.load(response)

    results = payload.get("results", [])
    records: list[dict] = []
    for index, item in enumerate(results, start=1):
        records.append(
            {
                "pokemon_id": index,
                "name": item.get("name"),
                "url": item.get("url"),
            }
        )
    return records


def main() -> None:
    pipeline = dlt.pipeline(
        pipeline_name="pokemon_pipeline",
        destination="duckdb",
        dataset_name="pokemon_data",
    )

    load_info = pipeline.run(fetch_pokemon(limit=30), table_name="pokemon")
    print(load_info)


if __name__ == "__main__":
    main()