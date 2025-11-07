import sqlite3

class DataBaseWrapper:
    def __init__(self, db_name):
        db_path = f"{db_name}.db"
        """Inicializa la conexión a SQLite"""
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()

    def create_tables(self):
        """Crea las tablas principales si no existen"""
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS senadores (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            partido TEXT,
            provincia TEXT
        )""")

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS proyectos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            senador_id INTEGER,
            link TEXT,
            expediente TEXT,
            mesa_entrada TEXT,
            extracto TEXT,
            FOREIGN KEY(senador_id) REFERENCES senadores(id)
        )""")

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS personal (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            senador_id INTEGER,
            nombre TEXT,
            categoria TEXT,
            FOREIGN KEY(senador_id) REFERENCES senadores(id)
        )""")
        self.conn.commit()

    # ----------------- Inserciones -----------------

    def insert_senador(self, id, nombre, partido=None, provincia=None):
        self.cursor.execute("""
        INSERT OR IGNORE INTO senadores (id, nombre, partido, provincia)
        VALUES (?, ?, ?, ?)
        """, (id, nombre, partido, provincia))
        self.conn.commit()

    def insert_proyecto(self, senador_id, link, expediente=None, mesa_entrada=None, extracto=None):
        self.cursor.execute("""
        INSERT INTO proyectos (senador_id, link, expediente, mesa_entrada, extracto)
        VALUES (?, ?, ?, ?, ?)
        """, (senador_id, link, expediente, mesa_entrada, extracto))
        self.conn.commit()

    def insert_personal(self, senador_id, nombre, categoria):
        self.cursor.execute("""
        INSERT INTO personal (senador_id, nombre, categoria)
        VALUES (?, ?, ?)
        """, (senador_id, nombre, categoria))
        self.conn.commit()

    # ----------------- Consultas -----------------

    def query(self, sql, params=None):
        """Ejecuta una consulta y devuelve resultados"""
        params = params or ()
        self.cursor.execute(sql, params)
        return self.cursor.fetchall()

    # ----------------- Cierre -----------------

    def close(self):
        self.conn.close()

