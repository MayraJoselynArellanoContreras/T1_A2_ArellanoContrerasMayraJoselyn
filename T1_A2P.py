"""
Ejemplo TDA: Vector Especial Mutable en Python

Funcionalidades:
1) Crear vector
2) Mostrar elementos
3) Agregar al inicio y al final
4) Insertar en posición
5) Eliminar inicio, final o posición específica
6) Invertir vector
7) Buscar elemento
"""

class VectorEspecial:
    def __init__(self, tam):
        self.vector = [0]*tam
        if tam >= 4:
            self.vector[0] = 8
            self.vector[1] = 5
            self.vector[2] = 9
            self.vector[3] = 1

    def mostrar_elementos(self):
        print("Vector:", self.vector)

    def obtener_inicial(self):
        return self.vector[0]

    def obtener_final(self):
        return self.vector[-1]

    def agregar_al_final(self, dato):
        self.vector.append(dato)

    def agregar_al_inicio(self, dato):
        self.vector.insert(0, dato)

    def insertar_en_posicion(self, pos, dato):
        if 0 <= pos <= len(self.vector):
            self.vector.insert(pos, dato)
        else:
            print("Posición inválida.")

    def eliminar_inicio(self):
        if self.vector:
            self.vector.pop(0)

    def eliminar_final(self):
        if self.vector:
            self.vector.pop()

    def eliminar_en_posicion(self, pos):
        if 0 <= pos < len(self.vector):
            self.vector.pop(pos)
        else:
            print("Posición inválida.")

    def invertir(self):
        self.vector.reverse()

    def buscar(self, dato):
        try:
            return self.vector.index(dato)
        except ValueError:
            return -1

    def cantidad_elementos(self):
        return len(self.vector)


def menu():
    v = VectorEspecial(4)

    while True:
        print("\n--- MENÚ VECTOR ESPECIAL ---")
        print("1. Mostrar todos los elementos")
        print("2. Obtener elemento inicial")
        print("3. Obtener elemento final")
        print("4. Agregar al final")
        print("5. Agregar al inicio")
        print("6. Insertar en posición")
        print("7. Eliminar inicio")
        print("8. Eliminar final")
        print("9. Eliminar en posición")
        print("10. Invertir vector")
        print("11. Buscar elemento")
        print("12. Salir")
        opcion = input("Opción: ")

        if opcion == "1":
            v.mostrar_elementos()
        elif opcion == "2":
            print("Elemento inicial:", v.obtener_inicial())
        elif opcion == "3":
            print("Elemento final:", v.obtener_final())
        elif opcion == "4":
            dato = int(input("Dato a agregar al final: "))
            v.agregar_al_final(dato)
        elif opcion == "5":
            dato = int(input("Dato a agregar al inicio: "))
            v.agregar_al_inicio(dato)
        elif opcion == "6":
            pos = int(input("Posición: "))
            dato = int(input("Dato: "))
            v.insertar_en_posicion(pos, dato)
        elif opcion == "7":
            v.eliminar_inicio()
            print("Elemento eliminado del inicio.")
        elif opcion == "8":
            v.eliminar_final()
            print("Elemento eliminado del final.")
        elif opcion == "9":
            pos = int(input("Posición a eliminar: "))
            v.eliminar_en_posicion(pos)
        elif opcion == "10":
            v.invertir()
            print("Vector invertido.")
        elif opcion == "11":
            dato = int(input("Dato a buscar: "))
            pos = v.buscar(dato)
            if pos != -1:
                print(f"Elemento encontrado en posición {pos}")
            else:
                print("Elemento no encontrado.")
        elif opcion == "12":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
