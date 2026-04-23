from model import Model
import winsound

class Controller:
    def __init__(self):
        self.model = Model()
        self.view = None

    def set_view(self, view):
        self.view = view

    def obtener_carros(self):
        return self.model.carros

    def seleccionar_carro(self, carro):
        self.model.seleccionado = carro
        self.view.mostrar_detalle(carro)

    def incrementar_click(self):
        self.model.seleccionado.clicks += 1

        # 🔊 sonido al hacer click
        winsound.MessageBeep()

        self.model.guardar_datos()
        self.view.actualizar_contador(self.model.seleccionado)

    def resetear(self):
        self.model.seleccionado.clicks = 0
        winsound.MessageBeep(winsound.MB_ICONHAND)
        self.model.guardar_datos()
        self.view.actualizar_contador(self.model.seleccionado)

    def cerrar_app(self):
        self.model.guardar_datos()
        self.view.root.destroy()
        