
import pandas as pd

from scraper.scraper import obtener_libros
from scraper.database import guardar_libros

# Obtener los libros
libros = obtener_libros()

# Guardar en CSV
df = pd.DataFrame(libros)

df.to_csv(
    "data/productos.csv",
    index=False,
    encoding="utf-8-sig"
)

# Guardar en SQLite
guardar_libros(libros)

print("Scraping finalizado correctamente")
print(f"Cantidad de libros extraídos: {len(libros)}")
print("Archivo guardado en data/productos.csv")
