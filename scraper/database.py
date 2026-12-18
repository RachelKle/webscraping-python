
import sqlite3


def guardar_libros(libros, db_path="data/productos.db"):

    # Conectar con la base de datos
    conexion = sqlite3.connect(db_path)

    cursor = conexion.cursor()

    # Crear la tabla si no existe
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT,
            precio TEXT,
            disponibilidad TEXT,
            calificacion TEXT
        )
    """)

    # Eliminar registros anteriores
    cursor.execute("DELETE FROM libros")

    # Insertar los nuevos libros
    cursor.executemany("""
        INSERT INTO libros (
            titulo,
            precio,
            disponibilidad,
            calificacion
        )
        VALUES (?, ?, ?, ?)
    """, [
        (
            libro["titulo"],
            libro["precio"],
            libro["disponibilidad"],
            libro["calificacion"]
        )
        for libro in libros
    ])

    conexion.commit()
    conexion.close()

    print("Libros guardados correctamente en SQLite")
