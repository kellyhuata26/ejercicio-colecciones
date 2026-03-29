# Programa de estudiantes con notas

# Crear diccionario con siguentes datos
estudiantes = {
    "Dayana": 9,
    "Juan": 8,
    "Maira": 10,
    "Jorge": 7
}

# Mostrar estudiantes
print("Lista de estudiantes:")
for nombre in estudiantes:
    print(nombre, "tiene nota", estudiantes[nombre])

# Agregar un nuevo estudiante
nuevo = input("\nIngrese un nuevo estudiante: ")
nota_nueva = float(input("Ingrese su nota: "))
estudiantes[nuevo] = nota_nueva

# Mostrar actualizado
print("\nLista actualizada:")
for nombre in estudiantes:
    print(nombre, "tiene nota", estudiantes[nombre])

# Buscar estudiante
buscar = input("\nIngrese el nombre a buscar: ")
if buscar in estudiantes:
    print("La nota es:", estudiantes[buscar])
else:
    print("No existe")

# Eliminar estudiante
eliminar = input("\nIngrese el nombre a eliminar: ")
if eliminar in estudiantes:
    estudiantes.pop(eliminar)
    print("Eliminado correctamente")
else:
    print("No encontrado")