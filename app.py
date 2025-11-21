import csv

# Creamos el inventario para guardar PRODUCTO, PRECIO, CANTIDAD
inventario = []

while True:
    print("\n====== ¡MENU PRINCIPAL DEL INVENTARIO! =====")
    print(" 1. Agregar Producto ")
    print(" 2. Mostrar Inventario ")
    print(" 3. Buscar Producto ")
    print(" 4. Actualizar Producto ")
    print(" 5. Eliminar Producto ")
    print(" 6. Calcular Estadísticas ")
    print(" 7. Guardar inventario en csv ")
    print(" 8. Salir ")
    
    opcion = input(" ELIGE UNA OPCIÓN (1 - 8): ")

    # Opción salir
    if opcion == "8":
        print(" ¡HAS SALIDO DEL MENÚ! ")
        break

    # Opción 1: Agregar producto
    elif opcion == "1":
        print("====================================================")
        nombre_producto = input(" Dame el nombre del producto que deseas agregar: ")
        
        try:
            precio_producto = float(input(" Dame el precio del producto que deseas agregar: "))
            cantidad_producto = int(input(" Dame la cantidad de productos que deseas agregar: "))
        except ValueError:
            print(" Error: Ingresaste un valor no numérico. Intenta de nuevo.")
            continue

        producto = {
            "nombre": nombre_producto,
            "precio": precio_producto,
            "cantidad": cantidad_producto
        }
        inventario.append(producto)

        print(f" ¡Producto '{nombre_producto}' agregado con éxito!")

    # Opción 2: Mostrar inventario
    elif opcion == "2":
        if not inventario:
            print(" ¡TU LISTA DE PRODUCTOS ESTÁ VACÍA!.. AGREGA UN PRODUCTO.")
        else:
            print("--------------PRODUCTOS REGISTRADOS------------------")
            for producto in inventario:
                print(f"Nombre: {producto['nombre']} | Precio: ${producto['precio']:.2f} | Cantidad: {producto['cantidad']} unidades")

    # Opción 3: Buscar producto
    elif opcion == "3":
        buscar = input(" Ingresa el nombre del producto que deseas buscar: ")
        encontrado = False

        for producto in inventario:
            if producto["nombre"].lower() == buscar.lower():
                print("----------- PRODUCTO ENCONTRADO -----------")
                print(f"Nombre: {producto['nombre']}")
                print(f"Precio: ${producto['precio']:.2f}")
                print(f"Cantidad: {producto['cantidad']} unidades")
                encontrado = True
                break
        
        if not encontrado:
            print(f" El producto '{buscar}' NO se encuentra en el inventario ")

    # Opción 4: Actualizar producto
    elif opcion == "4":
        actualizar = input(" Ingresa el nombre del producto que deseas actualizar: ")
        encontrado = False

        for producto in inventario:
            if producto["nombre"].lower() == actualizar.lower():
                print(" ¿Qué dato deseas actualizar? ")
                print(" 1. Nombre")
                print(" 2. Precio")
                print(" 3. Cantidad")

                opcion_update = input(" Elige una opción (1-3): ")

                if opcion_update == "1":
                    nuevo_nombre = input(" Ingresa el nuevo nombre: ")
                    producto["nombre"] = nuevo_nombre

                elif opcion_update == "2":
                    try:
                        nuevo_precio = float(input(" Ingresa el nuevo precio: "))
                        producto["precio"] = nuevo_precio
                    except ValueError:
                        print(" Error: precio inválido.")
                        continue

                elif opcion_update == "3":
                    try:
                        nueva_cantidad = int(input(" Ingresa la nueva cantidad: "))
                        producto["cantidad"] = nueva_cantidad
                    except ValueError:
                        print(" Error: cantidad inválida.")
                        continue
                else:
                    print(" ¡Opción inválida!")
                    continue

                print(" ¡Producto actualizado correctamente! ")
                encontrado = True
                break

        if not encontrado:
            print(f" El producto '{actualizar}' NO existe en el inventario ")

    # Opción 5: Eliminar producto
    elif opcion == "5":
        eliminar = input(" Ingresa el nombre del producto que deseas eliminar: ")
        encontrado = False

        for producto in inventario:
            if producto["nombre"].lower() == eliminar.lower():
                inventario.remove(producto)
                print(f" ¡Producto '{eliminar}' eliminado con éxito! ")
                encontrado = True
                break
        
        if not encontrado:
            print(f" El producto '{eliminar}' NO existe en el inventario ")

    # Opción 6: Estadísticas
    elif opcion == "6":
        if not inventario:
            print(" No hay productos para calcular estadísticas ")
        else:
            total_productos = len(inventario)
            total_unidades = sum(p["cantidad"] for p in inventario)
            valor_total = sum(p["cantidad"] * p["precio"] for p in inventario)

            print("------ ESTADÍSTICAS DEL INVENTARIO ------")
            print(f" Total de productos distintos: {total_productos}")
            print(f" Total de unidades sumadas: {total_unidades}")
            print(f" Valor total del inventario: ${valor_total:.2f}")

    # Opción 7: Guardar CSV
    elif opcion == "7":
        ruta = input(" Ingrese la ruta del archivo CSV (por ejemplo inventario.csv): ")

        try:
            with open(ruta, mode="w", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow(["Nombre", "Precio", "Cantidad"])
                for p in inventario:
                    escritor.writerow([p["nombre"], p["precio"], p["cantidad"]])

            print(f" ¡Inventario guardado exitosamente en '{ruta}'!")
        except Exception as e:
            print(f" Error al guardar el archivo: {e}")
