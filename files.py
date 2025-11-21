import csv
import os

def guardar_csv(inventario, ruta, incluir_header=True):
    if not inventario:
        print(" El inventario está vacío, no se puede guardar un archivo sin datos.")
        return
    
    # Los nombres correctos según tu inventario
    fieldnames = ['nombre', 'precio', 'cantidad']

    try:
        with open(ruta, 'w', newline='', encoding='utf-8') as csfile:
            writer = csv.DictWriter(csfile, fieldnames=fieldnames, delimiter=',')

            if incluir_header:
                writer.writeheader()

            for producto in inventario:
                writer.writerow(producto)

        print(f" INVENTARIO GUARDADO EN: {os.path.abspath(ruta)}")

    except IOError as e:
        print(f" ERROR AL GUARDAR EL ARCHIVO CSV en '{ruta}':")
        print(f" Problema de permisos o escritura: {e}")

    except Exception as e:
        print(f" OCURRIÓ UN ERROR INESPERADO AL GUARDAR EL ARCHIVO. {e}")
