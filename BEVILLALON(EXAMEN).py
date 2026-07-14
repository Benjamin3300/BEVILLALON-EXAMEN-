Juegos=[]

def nombre_juego():
    nombre = input("Ingrese el nombre del juego: ")
    return nombre

inventario = { 'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    }

def mostrar_menu():
    print("==== MENU PRINCIPAL ====")
    print("1. Stock por plataforma")
    print("2. Busqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")


opción=input("Ingrese una opción (1-6)")

if opción == "1":
    plataforma = input("Ingrese la plataforma (PC, Switch, PS5, Xbox): ")
    for juego in Juegos:
        if juego['plataforma'] == plataforma:
            print(f"Nombre: {juego['nombre']}, Precio: {juego['precio']}, Stock: {juego['stock']}")


if opción == "2":
    precio_min = int(input("Ingrese el precio mínimo: 10000 "))
    precio_max = int(input("Ingrese el precio máximo: 20000"))
    for juego in Juegos:
        if precio_min <= juego['precio'] <= precio_max:
            print(f"Nombre: {juego['Eclipse Runner--G001']}, Precio: {juego['Mystic Farm--G005']['precio']}, Stock: {juego['Racing Pulse--G004']['stock']}")
  
else:
    print("Error: No hay juegos en ese rango de precio.")


if opción == "3":
    nombre = input("Ingrese el nombre del juego a actualizar: ")
    for juego in Juegos:
        if juego['nombre'] == nombre:
            nuevo_precio = int(input("Ingrese el nuevo precio: "))
            juego['precio'] = [True, nuevo_precio]
            print(f"Precio actualizado a {nuevo_precio} para el juego {nombre}.")
            break

elif opción == "3":
    print("Error: El codigo no existe.")



if opción == "4":
    nombre = input("Ingrese el nombre del juego: ")
    plataforma = input("Ingrese la plataforma (PC, Switch, PS5, Xbox): ")
    precio = int(input("Ingrese el precio: "))
    stock = int(input("Ingrese el stock: "))
    juego_nuevo = {'nombre': nombre, 'plataforma': plataforma, 'precio': precio, 'stock': stock}
    Juegos.append(juego_nuevo)
    print(f"Juego {nombre} agregado exitosamente.")

elif opción == "4":
    nombre = input("Ingrese el nombre del juego a eliminar: ")
    for juego in Juegos:
        if juego['nombre'] == nombre:
            Juegos.remove(juego)
            print(f"Juego {nombre} eliminado exitosamente.")
            break
    else:
        print("Juego no encontrado.")


if opción == "5":
    nombre = input("Ingrese el nombre del juego a eliminar: ")
    for juego in Juegos:
        if juego['nombre'] == nombre:
            Juegos.remove(juego)
            print(f"Juego {nombre} eliminado exitosamente.")
            break
    else:
        print("Juego no encontrado.")

elif opción == "5":
    print("Error: El juego no existe.")


if opción == "6":
    print("Saliendo del programa...")
    exit()




