class Mascota:
    """Representa una mascota del mundo real."""

    def __init__(self, nombre: str, especie: str, edad: int, peso: float):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso

    def alimentar(self, gramos: float) -> None:
        """Simula la alimentación de la mascota."""
        if gramos <= 0:
            print("La cantidad de alimento debe ser mayor que cero.")
            return

        print(f"{self.nombre} ha recibido {gramos:.0f} gramos de alimento.")

    def celebrar_cumpleanos(self) -> None:
        """Aumenta la edad de la mascota al cumplir años."""
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tiene {self.edad} años.")

    def mostrar_informacion(self) -> None:
        """Muestra los datos principales de la mascota."""
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
        print(f"Peso: {self.peso:.1f} kg")


if __name__ == "__main__":
    perro = Mascota("Max", "Perro", 3, 12.5)
    gato = Mascota("Mishi", "Gato", 2, 4.2)

    print("Mascota 1")
    perro.mostrar_informacion()
    perro.alimentar(250)
    perro.celebrar_cumpleanos()

    print("\nMascota 2")
    gato.mostrar_informacion()
    gato.alimentar(180)
    gato.celebrar_cumpleanos()
