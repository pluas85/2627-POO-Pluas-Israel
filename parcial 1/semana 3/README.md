# Tarea Semana 3: Comparación entre Programación Tradicional y POO

## Datos del estudiante

- **Universidad:** __________________________________________
- **Nombre del estudiante:** _________________________________
- **Curso:** ________________________________________________
- **Nombre de la tarea:** Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

## Descripción

Esta actividad registra y muestra la información básica de una mascota (nombre, especie y edad) usando dos enfoques:

- **Programación tradicional:** funciones que solicitan y muestran los datos.
- **Programación orientada a objetos (POO):** una clase `Mascota` agrupa los atributos y comportamientos de cada mascota.

## Breve descripción de los programas

El programa tradicional solicita por teclado el nombre, la especie y la edad de una mascota. Una función registra los datos y otra los presenta de forma organizada.

El programa POO define la clase `Mascota`, que guarda esos datos como atributos y ofrece métodos para mostrar la información y hacer un sonido. En `main.py` se crean dos objetos de ejemplo y se ejecutan sus métodos.

## Reflexión

En la programación tradicional, los datos se reciben y se pasan entre funciones, por lo que la solución se organiza alrededor de las acciones que se realizan. En POO, los datos y las acciones relacionadas se agrupan en una clase y cada objeto representa una mascota concreta. Para este ejemplo, ambos enfoques resuelven el mismo problema; la POO facilita reutilizar la estructura para varias mascotas, mientras que la versión tradicional permite ver de manera directa cómo unas funciones trabajan con datos.

## Estructura

```text
semana 3/
├── programacion_tradicional/
│   └── tradicional.py
└── programacion_poo/
    ├── main.py
    └── mascota.py
```

## Ejecución

Desde la carpeta del repositorio, ejecutar cada programa con Python:

```text
python "parcial 1\semana 3\programacion_tradicional\tradicional.py"
python "parcial 1\semana 3\programacion_poo\main.py"
```

El programa tradicional solicita los datos por teclado. El programa POO crea dos mascotas de ejemplo, muestra su información y ejecuta el método para hacer sonido.
