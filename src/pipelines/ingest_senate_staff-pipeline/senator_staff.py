import requests
from bs4 import BeautifulSoup
import json

BASE_URL = "https://www.senado.gob.ar"

def get_senator_staff(senator_id):
    """
    Dado un ID de senador, devuelve un JSON con su personal.
    """
    url = f"{BASE_URL}/senadores/senador/{senator_id}"
    r = requests.get(url)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")

    # Buscar la tabla de personal por clase y summary
    table = soup.find("table", class_="table table-bordered", summary="Listado de Agentes.")
    if not table:
        print("⚠️ No se encontró la tabla de personal")
        return {"senator_id": senator_id, "staff": []}

    staff_list = []
    # Suponemos que la primera fila es encabezado

    tds = table.find_all("td")
    staff_list = []

    # Iterar de a 2: [categoria, nombre], [categoria, nombre], ...
    for i in range(0, len(tds), 2):
        categoria = tds[i].get_text(strip=True)
        nombre = tds[i+1].get_text(strip=True)
        staff_list.append({
            "nombre": nombre,
            "categoria": categoria
        })
    return {"senator_id": senator_id, "staff": staff_list}


# Ejemplo de uso
if __name__ == "__main__":
    senator_id = 522  # reemplazar con cualquier ID
    data = get_senator_staff(senator_id)

    with open(f"staff_senator_{senator_id}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"✅ Se guardaron {len(data['staff'])} agentes en staff_senator_{senator_id}.json")
