import pandas as pd

productos = (
    ("Sabritas", 23, 10),
    ("Coca-Coca", 35, 7),
    ("Cheetos", 22.5, 20),
    ("Doritos", 20, 12),
    ("Tostitos", 21, 4)
)

df_productos = pd.DataFrame(productos, columns=["Producto", "Precio", "Stock"])

print("Inventario de productos:")
print(df_productos)

print("\nProductos con stock bajo:")
print(df_productos[df_productos["Stock"] < 10])
