from mascota import Mascota


def main() -> None:
    # Cada objeto mantiene sus propios datos de mascota.
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Mishi", "Gato", 2)

    # Se ejecutan los métodos para mostrar la información y el sonido.
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()
