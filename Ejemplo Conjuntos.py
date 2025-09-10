import pandas as pd

participantes = [
    ("Francisco", "Python"),
    ("Fernando", "Bases de Datos"),
    ("Karla", "Python"),
    ("Sofía", "Python"),
    ("Fernando", "Python"),
    ("Luis", "Bases de Datos"),
    ("Francisco", "Bases de Datos"),
]

df_participantes = pd.DataFrame(participantes, columns=["Nombre", "Taller"])

print("Participantes en talleres:")
print(df_participantes)

taller_python = set(df_participantes[df_participantes["Taller"] == "Python"]["Nombre"])
taller_bd = set(df_participantes[df_participantes["Taller"] == "Bases de Datos"]["Nombre"])

print("\nParticipantes en Python:", taller_python)
print("Participantes en Bases de Datos:", taller_bd)

participantes_ambos = taller_python & taller_bd
print("\nParticipantes en ambos talleres:", participantes_ambos)

