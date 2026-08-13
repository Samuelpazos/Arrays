import tkinter as tk
from tkinter import ttk


def obtener_resultado(opcion):
    mma_fighters = ["topuria", "mcgregor", "khabib", "makachev", "volkanovski"]
    mma_fighters.insert(2, "Estructuras de datos")

    champions = [
        ["realMadrid", "atleticoMadrid", "psg"],
        ["barcelona", "manchesterUnited", "liverpool"],
        ["juventus", "milan", "inter"],
    ]

    if opcion == "1":
        return f"Valor en la posición 1: {mma_fighters[1]}"
    elif opcion == "2":
        return f"Lista después de insertar: {mma_fighters}"
    elif opcion == "3":
        indice = mma_fighters.index("Estructuras de datos")
        return f"Índice de 'Estructuras de datos': {indice}"
    elif opcion == "4":
        return f"Valor en champions[1][1]: {champions[1][1]}"
    elif opcion == "5":
        champions[2].pop(2)
        return f"Lista actualizada: {champions}"
    elif opcion == "6":
        champions[2].pop(2)
        indice_milan = champions[2].index("milan")
        return f"Índice de 'milan' dentro de la sublista: {indice_milan}"
    else:
        return "Selecciona una opción válida."


class InterfazArrays(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Arreglos y listas anidadas")
        self.geometry("700x500")
        self.minsize(620, 420)

        ttk.Style().theme_use("clam")

        lbl_titulo = ttk.Label(
            self,
            text="Ejemplo de arreglos y listas anidadas",
            font=("Arial", 16, "bold"),
            padding=10,
        )
        lbl_titulo.pack(pady=(10, 0))

        lbl_opcion = ttk.Label(self, text="Selecciona qué resultado quieres mostrar:")
        lbl_opcion.pack(pady=(10, 5))

        self.opcion = ttk.Combobox(
            self,
            values=[
                ("1", "Mostrar valor en la posición 1"),
                ("2", "Mostrar lista con inserción"),
                ("3", "Mostrar índice de 'Estructuras de datos'"),
                ("4", "Mostrar champions[1][1]"),
                ("5", "Mostrar lista después de quitar 'inter'"),
                ("6", "Mostrar índice de 'milan'"),
            ],
            width=40,
            state="readonly",
        )
        self.opcion.current(0)
        self.opcion.pack(pady=5)

        btn_ejecutar = ttk.Button(self, text="Mostrar resultado", command=self.mostrar_resultado)
        btn_ejecutar.pack(pady=10)

        self.texto = tk.Text(self, width=80, height=18, wrap="word")
        self.texto.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        self.texto.config(state="disabled")

    def mostrar_resultado(self):
        seleccion = self.opcion.get()
        opcion = seleccion.split(" ", 1)[0] if seleccion else "1"
        resultado = obtener_resultado(opcion)

        self.texto.config(state="normal")
        self.texto.delete("1.0", tk.END)
        self.texto.insert(tk.END, resultado + "\n")
        self.texto.config(state="disabled")


if __name__ == "__main__":
    app = InterfazArrays()
    app.mainloop()
