from pathlib import Path

BASE_URL = "https://www.senado.gob.ar"

# nombre del paquete = nombre de la carpeta dentro de src
PACKAGE_NAME = "scrapper"


def find_project_root(package_name=PACKAGE_NAME):
    p = Path(__file__).resolve()
    for parent in p.parents:
        # Si esta carpeta padre tiene una subcarpeta con el nombre del paquete, encontramos la raíz
        if (parent / package_name).exists():
            return parent / package_name
    raise RuntimeError("No se pudo determinar la raíz del proyecto.")


PROJECT_ROOT = find_project_root()

RAW_DOWNLOADS_PATH = PROJECT_ROOT / "raw_downloads"
RAW_DOWNLOADS_PATH.mkdir(exist_ok=True, parents=True)
