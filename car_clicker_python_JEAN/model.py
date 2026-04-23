import json
import os

class Car:
    def __init__(self, nombre, imagen):
        self.nombre = nombre
        self.imagen = imagen
        self.clicks = 0


class Model:
    def __init__(self):
        self.carros = [
            Car("Convertible", "img/convertible.jpg"),
            Car("Camaro", "img/chevrolet-camaro.jpg"),
            Car("Charger", "img/dodge-charger.jpg"),
            Car("Mustang", "img/ford-mustang.jpg"),
            Car("Mercedes", "img/mercedes-benz.jpg")
        ]

        self.seleccionado = self.carros[0]
        self.cargar_datos()

    def guardar_datos(self):
        data = {carro.nombre: carro.clicks for carro in self.carros}
        with open("datos.json", "w") as f:
            json.dump(data, f)

    def cargar_datos(self):
        if os.path.exists("datos.json"):
            with open("datos.json", "r") as f:
                data = json.load(f)
                for carro in self.carros:
                    if carro.nombre in data:
                        carro.clicks = data[carro.nombre]