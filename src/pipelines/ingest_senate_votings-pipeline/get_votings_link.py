import requests
from bs4 import BeautifulSoup
from constants import BASE_URL


def get_votaciones_links(year: int, max_pages: int = 20):
    """
    Recorre todas las páginas del listado de votaciones de un año dado
    y devuelve un JSON con fecha y link del detalle.
    """
    session = requests.Session()
    url = f"{BASE_URL}/votaciones/actas"

    # 1️⃣ Primero hace el POST con el año
    response = session.post(url, data={
        "busqueda_actas[anio]": str(year),
        "busqueda_actas[titulo]": ""
    })
    soup = BeautifulSoup(response.text, "html.parser")

    results = []
    page = 1

    while True:
        rows = soup.select("table#actasTable tbody tr")
        for row in rows:
            fecha = row.find("td").get_text(strip=True).split()[-1]
            link_tag = row.select_one("a[href*='/votaciones/detalleActa/']")
            if link_tag:
                link = BASE_URL + link_tag["href"]
                results.append({"fecha": fecha, "link": link})

        # 🔁 Intentar pasar a la siguiente página
        next_link = soup.find("a", string=lambda s: s and "Siguiente" in s)
        if not next_link or page >= max_pages:
            break

        # Cargar siguiente página
        next_url = BASE_URL + next_link["href"]
        response = session.get(next_url)
        soup = BeautifulSoup(response.text, "html.parser")
        page += 1

    return results


# Ejemplo de uso
if __name__ == "__main__":
    get_votaciones_links(2025)
