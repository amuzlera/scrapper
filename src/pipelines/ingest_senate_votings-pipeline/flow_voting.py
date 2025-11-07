from prefect import flow, task
from prefect.filesystems import LocalFileSystem
from constants import PROJECT_ROOT
from datetime import datetime
from pathlib import Path

from get_votings_link import get_votaciones_links
from get_and_process_votings import download_excel_from_page
from preprocess_votings import preprocess_votaciones
from ingest_votings import ingest_votaciones
import json


# Carpeta raíz donde se guardan outputs
output_path = PROJECT_ROOT / "ingest_senate_votings-pipeline/votaciones"
ts = datetime.now().strftime("%Y%m%d-%H%M")

storage = LocalFileSystem(basepath=output_path)


def to_bytes(data):
    if isinstance(data, (bytes, bytearray)):
        return data
    return json.dumps(data, ensure_ascii=False).encode("utf-8")


@task(name="Get Voting Links")
def step_get_links(year: int = 2025):
    links = get_votaciones_links(year)
    links_bytes = to_bytes(links)
    output_path = storage.write_path(f"{ts}_voting_links.json", links_bytes)
    return output_path


@task
def step_download_excels(links_path: str):
    output_folder = Path(storage.basepath) / "voting_results" / ts
    output_folder.mkdir(parents=True, exist_ok=True)
    with open(links_path, "r", encoding="utf-8") as f:
        links_data = json.load(f)
    for i, data in enumerate(links_data):
        download_excel_from_page(data.get("link"), output_folder / f"{i}_voting_results.csv")
        break
    return str(output_folder)


@task
def step_preprocess(excels_folder: str):
    csv_path = storage.basepath / "02_votaciones_preprocessed.csv"
    preprocess_votaciones(excels_folder, csv_path)
    return str(csv_path)


@task
def step_ingest(csv_path: str):
    ingest_votaciones(csv_path)
    return True


@flow(name="pipeline-votaciones")
def pipeline_votaciones():
    links_path = step_get_links()
    excels_folder = step_download_excels(links_path)
 #   csv_path = step_preprocess(excels_folder)
 #   step_ingest(csv_path)


if __name__ == "__main__":
    ts = datetime.now().strftime("%Y%m%d-%H%M")
    run_name = f"voting_run_{ts}"
    pipeline_votaciones.with_options(name=run_name)()
