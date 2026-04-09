from PyQt5 import QtWidgets, uic
from clases.calculadora import Calculadora
from pathlib import Path

class VentanaCalculadora(QtWidgets.QDialog):
    def __init__(self):
       super().__init__()
       ui_path = Path(__file__).resolve().parents[1] / "gui" / "ventana_calculadora.ui"
       uic.loadUi(str(ui_path), self)
       self.show()

       self.boton_sumar.clicked.connect(self.botonSumarClick)
    def botonSumarClick(self):
        num1 = int(self.edit_numero1.text())
        num2 = int(self.edit_numero2.text())
        cal = Calculadora(num1,num2)
        cal.calcularSuma()
        self.label_resultado.setText(str(cal.resultado))
