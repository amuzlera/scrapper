from playwright.sync_api import sync_playwright
import os


def download_excel_from_page(url, download_dir):
    os.makedirs(download_dir, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()
        page.goto(url)

        # Esperar que la tabla se cargue
        page.wait_for_selector("#tabla", timeout=10000)

        # Clic en el botón que dispara la exportación a Excel
        with page.expect_download() as download_info:
            page.click("#exportar-excel")  # el botón que dispara el Excel
        download = download_info.value

        # Guardar el archivo descargado
        download_path = os.path.join(download_dir, download.suggested_filename)
        download.save_as(download_path)
        print(f"✅ Archivo descargado en: {download_path}")

        browser.close()
        return download_path


# Ejemplo de uso
if __name__ == "__main__":
    # reemplazá con la URL real
    url = "https://www.senado.gob.ar/votaciones/detalleActa/2534"

    download_excel_from_page(url)
