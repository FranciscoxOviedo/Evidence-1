import pandas as pd

libros = {
    "ID": [201, 202, 203, 204],
    "Título": ["Estructura de Datos", "Introduccion a la Programacion", "Contabilidad Financiera", "Liderazgo y Emprendimiento"],
    "Tipo": ["Programacion", "Programacion", "Contabilidad", "Sociales"],
    "Disponibles": [3, 2, 5, 1]
}

df_libros = pd.DataFrame(libros)

print("Registro de libros:")
print(df_libros)

print("\nLibros de Programacion")
print(df_libros[df_libros["Tipo"] == "Programacion"])

print("\nTotal de libros disponibles:", df_libros["Disponibles"].sum())