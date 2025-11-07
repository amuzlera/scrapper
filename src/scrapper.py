from scrap_funcs.senator_projects import get_projects_links
from scrap_funcs.senator_staff import get_senator_staff
from db.data_base_wrapper import DataBaseWrapper


def scrape_senator_data(senator_id, db_wrapper):
    # Obtener y guardar proyectos
    projects_data = get_projects_links(senator_id)
    for project_link in projects_data["projects"]:
        db_wrapper.insert_proyecto(senator_id, project_link)

    # Obtener y guardar personal
    staff_data = get_senator_staff(senator_id)
    for staff_member in staff_data["staff"]:
        db_wrapper.insert_personal(senator_id, staff_member["nombre"], staff_member["categoria"])

# Ejemplo de uso
if __name__ == "__main__":
    senator_id = 546  # reemplazar con cualquier ID
    db_wrapper = DataBaseWrapper("senadores")
    db_wrapper.create_tables()

    scrape_senator_data(senator_id, db_wrapper)

    print(f"✅ Datos del senador {senator_id} guardados en la base de datos.")
 
 
    staff = db_wrapper.query("SELECT * FROM personal WHERE senador_id=?", (senator_id,))
    print(staff)

    projects = db_wrapper.query("SELECT * FROM proyectos WHERE senador_id=?", (senator_id,))
    print(projects)
    db_wrapper.close()

