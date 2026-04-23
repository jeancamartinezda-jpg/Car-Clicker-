import tkinter as tk
from controller import Controller
from view import View

root = tk.Tk()
root.title("Car Clicker MVC - Jean")

controller = Controller()
view = View(root, controller)

controller.set_view(view)

# Mostrar el primero
controller.seleccionar_carro(controller.obtener_carros()[0])

# Guardar al cerrar con la X
def al_cerrar():
    controller.model.guardar_datos()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", al_cerrar)

root.mainloop()