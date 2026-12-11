def registrar_mascota() -> tuple[str, str, int]:
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad en años: "))

    return nombre, especie, edad


def mostrar_informacion(nombre: str, especie: str, edad: int) -> None:
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")


if __name__ == "__main__":
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)
