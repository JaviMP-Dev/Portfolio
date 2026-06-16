import random
import re
import pickle
from pathlib import Path

#CLASES DE LOS ERRORES


class TaquillaLlenaException(Exception):                                                                            #Except de Taquilla llena
    pass

class PinIncorrectoException(Exception):                                                                            #Except de Pin incorrecto
    pass

class TaquillaBloqueadaException(Exception):                                                                        #Except de Taquilla bloqueada
    pass


#CLASES DEL PROGRAMA


class Paquete:
    def __init__(self, id_paquete:str, tamanio:int)->None:
        self.id_paquete=id_paquete                                                                                  #ID personal del paquete
        self.codigo=None                                                                                            #Codigo de segueridad asociado al paquete
        self.para_cliente=False                                                                                     #Indica que lo puede recoger un  Cliente
        self.para_repartidor=False                                                                                  #Indica que lo puede recoger un Repartidor
        self.tamanio=tamanio                                                                                        #Tamaño del paquete

    def __str__(self)->str:
        return f"ID Paquete: {self.id_paquete} | Codigo: {self.codigo}"
    

class Taquilla:
    def __init__(self, id:str, tamanio:int)->None:
        self.id=id                                                                                                  #ID personal de la taquilla
        self.fallos=0                                                                                               #Cantidad de fallos de la taquilla
        self.tamanio=tamanio                                                                                        #Tamaño de la taquilla
        self.contenido=None                                                                                         #Contenido de la taquilla
    
    def __str__(self)->str:
        if self.contenido==None:                                                                                    #Determina si la taquilla tiene contenido
            return f"ID: {self.id} | Estado: Libre\nTaquilla Vacia"
        return f"ID: {self.id} | Estado: Ocupada\n{self.contenido}"


class EstacionLockers:
    def __init__(self, taquillas:list[Taquilla])->None:
        self.taquillas=taquillas                                                                                    #Lista de taquillas que contiene el Locker

    def recoger_paquete(self, usuario:str, id_p:str=None, codigo:str=None)->str:
        cont_cantidad=0                                                                                             #Se utiliza al hacer la recogida grupal
        for e in self.taquillas:
            if e.contenido!=None:                                                                                   #Determina si la taquilla tiene contenido
                if usuario=="Repartidor_grupal":                                                                    #Determina si es recogida grupal o individual
                    if e.contenido.para_repartidor:                                                                 #Determina si puede ser recogido por un repartidor
                        e.contenido.para_repartidor=False
                        e.contenido=None
                        cont_cantidad+=1
                        e.fallos=0
                else:
                    if self.verificar_codigo(id_p):                                                                 #Determina que la ID del paquete cumpla con el formato
                        if e.fallos != 3:                                                                           #Determina que la taquilla no ha llegado a su maximo de errores
                            if e.contenido.id_paquete==id_p:                                                        #Determina que el paquete solicitado se encuentra en alguna taquilla
                                if e.contenido.codigo==codigo:                                                      #Determina que codigo dado corresponda con el paquete coincidente
                                    if usuario=="Cliente":                                                          #Determina si el usuario es Cliente o Repartidor
                                        if e.contenido.para_cliente:                                                #Determina que el paquete lo puede recoger el Cliente
                                            e.contenido.para_cliente=False
                                            paquete=e.contenido
                                            e.contenido=None
                                            e.fallos=0
                                            return f"Se ha recogido: {paquete}"
                                        else:
                                            return "El cliente no puede recoger un paquete dejado por otro cliente."
                                    else:
                                        if e.contenido.para_repartidor:                                             #Determina que el paquete lo puede recoger el Repartidor
                                            e.contenido.para_repartidor=False
                                            paquete=e.contenido
                                            e.contenido=None
                                            e.fallos=0
                                            return f"Se ha recogido: {paquete}"
                                        else:
                                            return "Un repartidor no puede recoger un paquete dejado por otro repartidor."
                                else:
                                    e.fallos+=1
                                    raise PinIncorrectoException(f"Codigo Incorrecto, intentos restantes: {3 - e.fallos}")
                        else:
                            raise TaquillaBloqueadaException("Taquilla bloqueada, llame a un administrador para desbloquearla.")
                    else:
                        return "Formato de codigo de paquete incorrecto."
        if usuario=="Repartidor_grupal":                                                                            #Determina que si el resultado final es para recogida grupal
            return f"Se han recogido {cont_cantidad} de paquetes."
        return "Paquete no ubicado dentro del Locker."                                                              #Se devuelve si el paquete no existe
                    
    def depositar_paquete(self, usuario:str, paquete:Paquete)->str:
        if self.verificar_codigo(paquete.id_paquete):
            for e in self.taquillas:
                if e.contenido==None and e.tamanio==paquete.tamanio:                                                #Verifica que la taquilla esta vacia y su tamaño es valido para el paquete
                    if paquete.para_cliente==False and paquete.para_repartidor==False:                              #Verifica que el paquete no se ubica en el Locker (Impide depositar varias veces el mismo paquete)
                        print(f"Se abre la taquilla: {e.id}")
                        paquete.codigo=str(random.randint(0,999))                                                   #Genera el codigo de desbloqueo para extraer el paquete
                        if usuario=="Repartidor":
                            paquete.para_cliente=True
                            e.contenido=paquete
                            return (f"Se ha dejado el paquete:\n{paquete}")
                        elif usuario=="Cliente":
                            paquete.para_repartidor=True
                            e.contenido=paquete
                            return (f"Se ha dejado el paquete:\n{paquete}")
                    else:
                        return "Paquete no encontrado."
            raise TaquillaLlenaException ("No hay taquillas disponibles de el tamaño solicitado.")
        else:
            return "Formato de codigo de paquete incorrecto."
                
    def desbloquear_taquilla(self, id_taquilla:str)->str:
        for i in self.taquillas:
            if i.id==id_taquilla:                                                                                   #Verifica la ID de la taquilla
                i.fallos=0
                return "Bloqueo de taquilla restaurado."
        return "Taquilla no encontrada."
                
    def visualizar_taquillas(self)->str:
        for i in self.taquillas:
            print("------------------------------")
            print(i)
        return "------------------------------"

    def verificar_codigo(self, id_paquete:str)->bool:
        if re.match("^[A-Z][0-9]{2}$", id_paquete):                                                                #Verifica que la ID del paquete corresponde con el formato
            return True
        return False
            

class Usuario:
    pass


class Cliente(Usuario):
    def recoger_paquete(self, lockers:EstacionLockers, id_p:str, codigo:str)->str:
        return lockers.recoger_paquete("Cliente", id_p, codigo)
        
    def depositar_paquete(self, lockers:EstacionLockers, id_p:str)->str:
        for i in lista_paquetes:
            if i.id_paquete==id_p:
                return lockers.depositar_paquete("Cliente", i)
        return "Paquete no encontrado."
        
        
class Repartidor(Usuario):
    def __init__(self, pin:int)->None:
        self.pin=pin

    def recoger_paquete(self, lockers:EstacionLockers, tipo:str, pin:str=None, id_p:str=None, codigo:str=None)->str:
        if tipo=="Grupal":
            if str(self.pin) == pin:                                                                                #Verifica el que el pin del repartidor sea coincidente
                return lockers.recoger_paquete("Repartidor_grupal")
            else:
                return "Pin de repartidor incorrecto"
        else:
            return lockers.recoger_paquete(None, id_p, codigo)

    

    def depositar_paquete(self, lockers:EstacionLockers, id_p:str)->str:
        for i in lista_paquetes:
            if i.id_paquete==id_p:
                    return lockers.depositar_paquete("Repartidor", i)
        return "Paquete no encontrado"
        

class Administrador(Usuario):
    def __init__(self, pin:int)->None:
        self.pin=pin

    def crear_paquete(self, id_paquete:str, tamanio:str, lista_paquetes:list[Paquete])->str:
        if re.search("^[A-Z][0-9]{2}$", id_paquete):
            if tamanio.lower() == "grande":
                tamanio = 3
            elif tamanio.lower() == "mediano":
                tamanio = 2
            elif tamanio.lower() == "pequeño":
                tamanio = 1
            else:
                return "Medida no valida"
        else:
            return "Codigo incorrecto ({1}Letra Mayuscula /{2}Numeros)"
        lista_paquetes.append(Paquete(id_paquete, tamanio))
        return f"Paquete creado: {lista_paquetes[-1]}"
            
    def verificar_admin(self, codigo:str)->bool:
        if str(self.pin) == codigo:
            return True
        

#PAQUETES Y TAQUILLAS REFERENCIALES

#paquetes=[Paquete("P23",3),Paquete("Q82",3),Paquete("Z75",3),Paquete("X21",3),Paquete("R23",3),Paquete("S82",3),
#          Paquete("I64",2),Paquete("A79",2),Paquete("G14",2),Paquete("H76",2),
#          Paquete("J24",1),Paquete("V29",1),Paquete("B66",1),Paquete("N84",1)]

#taquillas=[Taquilla("01",3),Taquilla("02",3),Taquilla("03",3),Taquilla("04",3),Taquilla("05",3),
#           Taquilla("06",2),Taquilla("07",2),Taquilla("08",2),Taquilla("09",2),Taquilla("10",2),Taquilla("11",2),Taquilla("12",2),Taquilla("13",2),
#           Taquilla("14",1),Taquilla("15",1),Taquilla("16",1),Taquilla("17",1),Taquilla("18",1),Taquilla("19",1),]



#INICIO DEL PROGRAMA

ruta_taquillas=Path(__file__).parent/"taquillas.pkl"
ruta_paquetes=Path(__file__).parent/"paquetes.pkl"

with open(ruta_taquillas, "rb") as taquillas_in, open(ruta_paquetes, "rb") as paquetes_in:

    lista_paquetes=pickle.load(paquetes_in)
    lista_taquillas=pickle.load(taquillas_in)



locker=EstacionLockers(lista_taquillas)
cliente=Cliente()
repartidor=Repartidor(54321)
administrador=Administrador(12345)


while True:
    try:    
        print("1 | Cliente\n2 | Repartidor\n3 | Administrador\nS | Salir")
        user=input("Elige un usuario: ")
        if user=="1":
            while True:
                print("1 | Dejar paquete\n2 | Recoger paquete\nS | Salir")
                opcion=input("Elige una opción: ")
                if opcion=="1":
                    id_p=input("ID del paquete({1}Letra Mayuscula /{2}Numeros): ")
                    print(cliente.depositar_paquete(locker, id_p))
                            
                elif opcion=="2":
                    id_p=input("ID del paquete({1}Letra Mayuscula /{2}Numeros): ")
                    codigo=input("Codigo del paquete: ")
                    print(cliente.recoger_paquete(locker, id_p, codigo))
                elif opcion.lower()=="s":
                    print("Saliendo")
                    break
                else:
                    print("Opción no valida.")
        elif user=="2":
            while True:
                print("1 | Dejar los paquetes\n2 | Recoger todos los paquetes\n3 | Recoger paquete individual\nS | Salir")
                opcion=input("Elige una opción: ")
                if opcion=="1":
                    id_p=input("ID del paquete({1}Letra Mayuscula /{2}Numeros): ")
                    print(repartidor.depositar_paquete(locker, id_p))
                elif opcion=="2":
                    pin=input("Escribe el codigo de repartidor: ")
                    print(repartidor.recoger_paquete(locker, "Grupal", pin))
                elif opcion=="3":
                    id_p=input("ID del paquete({1}Letra Mayuscula /{2}Numeros): ")
                    codigo=input("Codigo del paquete: ")
                    print(repartidor.recoger_paquete(locker, None, None, id_p, codigo))
                elif opcion.lower()=="s":
                    print("Saliendo")
                    break
                else:
                    print("Opción no valida.")
        elif user=="3":
            while True:
                print("1 | Crear paquete\n2 | Visualizar taquillas y desbloqueos\nS | Salir")
                opcion=input("Elige una opción: ")
                if opcion=="1":
                    codigo=input("Escribe el codigo de administrador: ")
                    if administrador.verificar_admin(codigo):
                        id_paquete=input("Di el Id del paquete ({1}Letra Mayuscula /{2}Numeros): ")
                        tamanio=input("Di el tamaño del paquete (Grande / Mediano / Pequeño): ")
                        print(administrador.crear_paquete(id_paquete, tamanio, lista_paquetes))
                    else:
                        print("Codigo administrador incorrecto.")
                elif opcion=="2":
                    codigo=input("Escribe el codigo de administrador: ")
                    if administrador.verificar_admin(codigo):
                        locker.visualizar_taquillas()
                        id_taquilla=input("Numero ID de taquilla: ")
                        print(locker.desbloquear_taquilla(id_taquilla))
                    else:
                        print("Codigo administrador incorrecto.")
                elif opcion.lower()=="s":
                    print("Saliendo")
                    break
                else:
                    print("Opción no valida.")
        elif user.lower()=="s":
            print("Saliendo\nGracias por usar este Locker")
            with open(ruta_taquillas, "wb") as taquillas_out, open(ruta_paquetes, "wb") as paquetes_out:
                pickle.dump(lista_taquillas, taquillas_out)
                pickle.dump(lista_paquetes, paquetes_out)
            break
        else:
            print("Usuario no valido")

    except TaquillaLlenaException as s:
        print(s)

    except PinIncorrectoException as s:
        print(s)

    except TaquillaBloqueadaException as s:
        print(s)