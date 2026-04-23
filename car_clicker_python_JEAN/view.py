import tkinter as tk
from PIL import Image, ImageTk

class View:
    def __init__(self, root, controller):
        self.controller = controller
        self.root = root
        self.imagen_actual = None

        # 🔥 COLORES
        self.bg_color = "#0D1B2A"      # Azul profundo
        self.gold = "#D4AF37"          # Dorado
        self.green = "#00C853"         # Verde
        self.orange = "#FF6D00"        # Naranja
        self.red = "#D50000"           # Rojo

        # Fondo general
        root.configure(bg=self.bg_color)

        # Frames
        self.frame_lista = tk.Frame(root, bg=self.bg_color)
        self.frame_lista.pack(side="left", padx=20, pady=20)

        self.frame_detalle = tk.Frame(root, bg=self.bg_color)
        self.frame_detalle.pack(side="right", padx=20, pady=20)

        # Nombre del carro (DORADO)
        self.label_nombre = tk.Label(
            self.frame_detalle,
            text="",
            font=("Arial", 18, "bold"),
            fg=self.gold,
            bg=self.bg_color
        )
        self.label_nombre.pack()

        # Imagen
        self.label_imagen = tk.Label(self.frame_detalle, bg=self.bg_color)
        self.label_imagen.pack()

        # Contador (VERDE)
        self.label_contador = tk.Label(
            self.frame_detalle,
            text="Clicks: 0",
            font=("Arial", 14, "bold"),
            fg=self.green,
            bg=self.bg_color
        )
        self.label_contador.pack()

        # 🟢 BOTÓN CLICK
        self.boton_click = tk.Button(
            self.frame_detalle,
            text="🔥 CLICK",
            width=15,
            bg=self.green,
            fg="white",
            activebackground="#69F0AE",
            font=("Arial", 12, "bold"),
            relief="flat"
        )
        self.boton_click.pack(pady=10)

        # 🟠 BOTÓN RESET
        self.boton_reset = tk.Button(
            self.frame_detalle,
            text="RESET",
            width=15,
            bg=self.orange,
            fg="white",
            activebackground="#FFAB40",
            font=("Arial", 11, "bold"),
            relief="flat",
            command=self.controller.resetear
        )
        self.boton_reset.pack(pady=5)

        # 🔴 BOTÓN CERRAR
        self.boton_cerrar = tk.Button(
            self.frame_detalle,
            text="❌ CERRAR",
            width=15,
            bg=self.red,
            fg="white",
            activebackground="#FF5252",
            font=("Arial", 11, "bold"),
            relief="flat",
            command=self.controller.cerrar_app
        )
        self.boton_cerrar.pack(pady=5)

        self.crear_lista()

    def crear_lista(self):
        for carro in self.controller.obtener_carros():
            btn = tk.Button(
                self.frame_lista,
                text=carro.nombre,
                width=20,
                bg="#1B263B",
                fg=self.gold,   # 🔥 dorado
                font=("Arial", 11, "bold"),
                relief="flat",
                command=lambda c=carro: self.controller.seleccionar_carro(c)
            )
            btn.pack(pady=5)

    def mostrar_detalle(self, carro):
        self.label_nombre.config(text=carro.nombre)
        self.label_contador.config(text=f"Clicks: {carro.clicks}")

        img = Image.open(carro.imagen)
        img = img.resize((300, 200))
        self.imagen_actual = ImageTk.PhotoImage(img)

        self.label_imagen.config(image=self.imagen_actual)

        self.boton_click.config(command=self.controller.incrementar_click)

    def actualizar_contador(self, carro):
        self.label_contador.config(text=f"Clicks: {carro.clicks}")
       