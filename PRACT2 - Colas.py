class Pila:
    def __init__(self):
        self.items = []

    def apilar(self, elemento):
        self.items.append(elemento)

    def desapilar(self):
        if not self.esta_vacia():
            return self.items.pop()
        return None

    def esta_vacia(self):
        return len(self.items) == 0
    
class LectorInverso:
    def __init__(self):
        self.pila = Pila()

    def ingresar_lineas(self):
        while True:
            linea = input("Ingresa una línea (o escribe 'fin' para terminar): ")
            if linea.lower() == "fin":
                break
            self.pila.apilar(linea)
        print("Líneas guardadas correctamente.")

    def imprimir_inverso(self):
        if self.pila.esta_vacia():
            print("No hay líneas almacenadas.")
            return
        print("\nContenido en orden inverso:\n")
        while not self.pila.esta_vacia():
            print(self.pila.desapilar())

def menu():
    lector = LectorInverso()
    while True:
        print("\n--- MENÚ ---")
        print("1. Ingresar líneas manualmente")
        print("2. Mostrar contenido en orden inverso")
        print("3. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            lector.ingresar_lineas()
        elif opcion == "2":
            lector.imprimir_inverso()
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    menu()

