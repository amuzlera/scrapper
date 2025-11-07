import requests
from bs4 import BeautifulSoup
import time
import json

BASE_URL = "https://www.senado.gob.ar"

def get_projects_links(senator_id):
    """
    Dado el ID de un senador, devuelve un JSON con todos los links de sus proyectos.
    """
    projects = []
    page_num = 1

    while True:
        url = f"{BASE_URL}/senadores/senador/{senator_id}?ProyectosSenador={page_num}"
        r = requests.get(url)
        if r.status_code != 200:
            print(f"⚠️ Error al acceder a la página {page_num}")
            break

        soup = BeautifulSoup(r.text, "html.parser")

        # Buscar links de proyectos
        found_links = []
        for a in soup.find_all("a", href=True):
            if "parlamentario/comisiones/verExp/" in a["href"]:
                full_link = a["href"] if a["href"].startswith("http") else BASE_URL + a["href"]
                found_links.append(full_link)

        if not found_links:
            # Si no se encuentra ningún proyecto en esta página, terminamos
            break

        projects.extend(found_links)
        print(f"Página {page_num}: {len(found_links)} proyectos encontrados")

        page_num += 1
        time.sleep(0.5)  # para no saturar el servidor

    # Guardar como JSON
    json_result = {"senator_id": senator_id, "projects": projects}
    return json_result


# Ejemplo de uso
if __name__ == "__main__":
    senator_id = 546  # reemplazar con cualquier ID
    data = get_projects_links(senator_id)

    with open(f"projects_senator_{senator_id}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"✅ Se guardaron {len(data['projects'])} proyectos en projects_senator_{senator_id}.json")
