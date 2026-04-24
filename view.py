import os #Para limpiar pantalla
import time #Para tiempo de espera de la pantalla
class View():
    """Clase de nombre Vista que permite poder imprimir en 
       pantalla la información a mostrar para el usuario.
    """
    #Contructor principal
    def __init__(self):
        self.informacion = ""

    def print(self,informacion):
        """Metodo para poder imprimir en terminal o CMD"""
        self.informacion = informacion
        print(self.informacion)
    
    def primer_menu(self):
        """Permite poder mostrar el menú principal de la aplicación"""
        self.print("-------------------Menú-------------------")
        self.print("| 1- Suma                                |")
        self.print("| 2- Resta                               |")
        self.print("| 3- Multiplicación                      |")
        self.print("| 4- División                            |")
        self.print("| 5- Salir                               |")
        self.print("------------------------------------------")

    def mensaje_final(self):
        """Permite poder mostrar el mensaje final de la aplicación"""
        self.print("------------------SALIR-------------------")
        self.print("|      Gracias por usar el programa      |")
        self.print("------------------------------------------")

    def resultado_final(self,resultado):
        """Permite poder imprimir el resultado final de proceso de la calculadora"""
        self.print("----------------RESULTADO-----------------")
        self.print(f"| El resultado es: {resultado}")
        self.print("------------------------------------------")
    
    def limpia_pantalla(self):
        """Permite poder limpia la pantalla"""
        #Agrega el nombre del sistema operativo en la variable
        nameSystem =os.name
        if nameSystem == "posix" or nameSystem == "mac" or nameSystem == 'java':
            #Para Unix/MacOs/BSD
            os.system("clear")
        elif nameSystem =="ce" or nameSystem =="nt" or nameSystem =="dos":
            #Para Dos/Windows
            os.system("cls")

    def tiempo_espera_pantalla(self,nduration):
        """Permite hacer un retraso de la pantalla"""
        time.sleep(nduration)
    