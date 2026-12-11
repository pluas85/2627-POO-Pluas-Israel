class Mascota:
    # El constructor guarda los atributos de cada objeto Mascota.
    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        # Muestra los atributos de esta instancia.
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} años")

    def hacer_sonido(self) -> None:
        # El sonido depende de la especie; las demás especies usan un mensaje genérico.
        especie = self.especie.strip().lower()
        if especie == "perro":
            sonido = "¡Guau!"
        elif especie == "gato":
            sonido = "¡Miau!"
        else:
            sonido = "hace un sonido."

        print(f"{self.nombre}: {sonido}")
