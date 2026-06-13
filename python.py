import random

# Caracteres posibles para la contraseña
caracteres = "*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

# Pedir longitud al usuario
longitud = int(input("Introduce la longitud de la contraseña: "))

# Variable donde se guardará la contraseña
contrasena = ""

# Generar contraseña aleatoria
for i in range(longitud):
    contrasena += random.choice(caracteres)

# Mostrar resultado
print("La contraseña generada es:", contrasena)
