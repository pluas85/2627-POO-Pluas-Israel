def registrar_mascota() -> tuple[str, str, int]:
    # Solicita los datos y los devuelve para que otras funciones los usen.
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad en años: "))

    return nombre, especie, edad


def mostrar_informacion(nombre: str, especie: str, edad: int) -> None:
    # Presenta de forma organizada los datos recibidos.
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")


if __name__ == "__main__":
    # Punto de entrada: registra una mascota y muestra sus datos.
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)
