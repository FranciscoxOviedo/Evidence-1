import pandas as pd

nombres = ["Francisco", "Luis", "Karla", "Fernando", "Sofía"]
edades = [22, 22, 19, 20, 23]
carreras = ["LTI", "LAE", "LCP", "LTI", "LNI"]

datos = {
    "Nombre": nombres,
    "Edad": edades,
    "Carrera": carreras
}

df = pd.DataFrame(datos)

print("Tabla de alumnos:")
print(df)

print("\nPromedio de edad:", df["Edad"].mean())
print("\nAlumnos de LTI:")
print(df[df["Carrera"] == "LTI"])
