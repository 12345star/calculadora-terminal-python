'''
-----------------------------------------------------------------
| Clase que controla las clases de la interface y la logica del |
| programa, principal.                                          |
-----------------------------------------------------------------
'''
from view import View
from logic import Logic
class Controller():
    """Constructor principal de controlador de acciones"""
    def __init__(self):
        self.option = 0
        self.numeroUno = 0
        self.numeroDos = 0
        self.new_view =View()
        self.new_logic = Logic()

    def initial(self):
        """Metodo encargado de poder hacer las acciones del aplicativo"""
        while self.option != 5:
            try:
                self.new_view.primer_menu()
                self.option = int(input())
                self.new_view.tiempo_espera_pantalla(1) #espera un segundo la pantalla
                self.new_view.limpia_pantalla() #Limpia pantalla
                if self.option !=5: #Para cuando no es salir se pide los números
                    self.new_view.print("Ingrese el valor número uno")
                    self.numeroUno = int(input())
                    self.new_view.print("Ingrese el valor númerico Dos")
                    self.numeroDos = int(input())
            except:#Error opcion incorrecta
                 self.option = 0    
            if self.option == 1: #opción de suma
                self.new_view.resultado_final(self.new_logic.method_suma(self.numeroUno,self.numeroDos))
            elif self.option == 2: #opción de resta
                self.new_view.resultado_final(self.new_logic.method_resta(self.numeroUno,self.numeroDos))
            elif self.option == 3: #opción de multiplicación
                self.new_view.resultado_final(self.new_logic.method_multiplicacion(self.numeroUno,self.numeroDos))
            elif self.option == 4: #opción de división
                self.new_view.resultado_final(self.new_logic.method_division(self.numeroUno,self.numeroDos))
            elif self.option == 5: #opción de salida del programa
                self.new_view.mensaje_final()
            else: #Caso donde hay un error
                self.new_view.print("La opción ingresada es incorrecta")

            self.new_view.tiempo_espera_pantalla(1)#espera un segundo la pantalla
            self.new_view.limpia_pantalla() #Limpia pantalla