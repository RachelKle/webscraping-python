
import sqlite3

from scraper.database import guardar_libros


libros_prueba = [
    {
        "titulo": "Libro de prueba 1",
        "precio": "£25.50",
        "disponibilidad": "In stock",
        "calificacion": "Three"
    },
    {
        "titulo": "Libro de prueba 2",
        "precio": "£30.00",
        "disponibilidad": "In stock",
        "calificacion": "Five"
    }
]


def test_guardar_libros(tmp_path):

    db_path = tmp_path / "test.db"

    guardar_libros(libros_prueba, str(db_path))

    conexion = sqlite3.connect(db_path)

    cantidad = conexion.execute(
        "SELECT COUNT(*) FROM libros"
    ).fetchone()[0]

    conexion.close()

    assert cantidad == 2


def test_no_generar_duplicados(tmp_path):

    db_path = tmp_path / "test.db"

    guardar_libros(libros_prueba, str(db_path))
    guardar_libros(libros_prueba, str(db_path))

    conexion = sqlite3.connect(db_path)

    cantidad = conexion.execute(
        "SELECT COUNT(*) FROM libros"
    ).fetchone()[0]

    conexion.close()

    assert cantidad == 2


def test_titulos_correctos(tmp_path):

    db_path = tmp_path / "test.db"

    guardar_libros(libros_prueba, str(db_path))

    conexion = sqlite3.connect(db_path)

    titulos = conexion.execute(
        "SELECT titulo FROM libros ORDER BY id"
    ).fetchall()

    conexion.close()

    assert titulos[0][0] == "Libro de prueba 1"
    assert titulos[1][0] == "Libro de prueba 2"


from scraper.scraper import obtener_libros


def test_obtener_libros():

    libros = obtener_libros()

    assert len(libros) == 1000


def test_libros_tienen_titulo_y_precio():

    libros = obtener_libros()

    for libro in libros:

        assert libro["titulo"] != ""
        assert libro["precio"] != ""







