import random
import os
import json
import sys

ATAQUE_BASICO = "Auto-ataque"

class Campeon:
    def __init__(self, nombre, max_vida, critico, evasion, max_mana, mana_regen, habilidades):
        self.nombre = nombre
        self.vida = max_vida
        self.max_vida = max_vida
        self.critico = critico
        self.evasion = evasion
        self.max_mana = max_mana
        self.mana = max_mana
        self.mana_regen = mana_regen
        self.habilidades = habilidades
       
    def atacar(self, otro, habilidad):
        if self.habilidades[habilidad]["efecto"] in [1,2]:
            crit = False
            if random.randint(1,100) <= self.critico:
                danio = round(self.habilidades[habilidad]["danio"]*1.5)
                crit = True
            else:
                danio = self.habilidades[habilidad]["danio"]
            if self.mana >= self.habilidades[habilidad]["costo"]:
                self.mana -= self.habilidades[habilidad]["costo"]
                if random.randint(1,100) > otro.evasion:
            
                    otro.vida -= danio

                    if not crit: 
                        print(f"\n{self.nombre} golpea a {otro.nombre} con {habilidad} e hizo {danio} de daño")
                    else:
                        print(f"\n{self.nombre} golpea a {otro.nombre} con {habilidad} e hizo {danio} de daño. Fue critico!")
                else:
                    print(f"\n{self.nombre} ha fallado su ataque")
                    return False
            else:
                print(F"\n{self.nombre} no tiene mana! Pierdes el turno")
                return False
            return self.habilidades[habilidad]["efecto"] ==2

        elif self.habilidades[habilidad]["efecto"] ==3:
            if self.mana >= self.habilidades[habilidad]["costo"]:
                danio = self.habilidades[habilidad]["danio"]
                self.mana -= self.habilidades[habilidad]["costo"]
                self.vida = min(self.max_vida,self.vida+danio)
                print(f"\n{self.nombre} ha sanado con {habilidad} y se cura {danio} de vida")
            else:
                print(F"\n{self.nombre} no tiene mana! Pierdes el turno")
            return False
            


    def alive(self):
        return self.vida > 0

    
    def recuperar_mana(self):
        self.mana = min(self.max_mana,self.mana_regen+self.mana)
  
           



def cargar_campeones():
    carpeta = os.path.dirname(os.path.abspath(__file__))
    ruta = os.path.join(carpeta, "campeones.json")
    try:
        with open(ruta,encoding='utf-8') as file:
            campeones = json.load(file)
    except FileNotFoundError:
        sys.exit("No encuentro campeones.json, ¿está en la carpeta del programa?")
    except json.JSONDecodeError as error:
        sys.exit(f"campeones.json tiene un error en la línea {error.lineno}")

    return campeones


def iniciar():
    campeones = cargar_campeones()
    campeones_objeto = []
    for c in campeones:
        try:
             campeones_objeto.append(Campeon(**c))
        except TypeError as error:
            sys.exit(f"Faltan parametros con el siguiente campeon: {c.get('nombre','(sin nombre)')}. \n{error}")
    for c in campeones_objeto:
        if ATAQUE_BASICO not in c.habilidades:
           raise ValueError(f"A {c.nombre} le falta el {ATAQUE_BASICO}")
        for d in c.habilidades:
            try:
                if c.habilidades[d]["efecto"] not in [1,2,3]:
                    raise ValueError(f"La habilidad {d} de {c.nombre} tiene un efecto que no es valido. Por favor corregir")
            except KeyError:
                raise KeyError(f"{c.nombre} tiene la habilidad {d} sin efecto incluido. Por favor corregir")
                
    return campeones_objeto

# FUNCIONES DE PANTALLA
def limpiar_pantalla():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")
def pausa():
    print()
    input("Presiona ENTER para continuar")
    limpiar_pantalla()

# FUNCIONES DEL JUEGO

 
def validar_opcion(entrada, rango):
    try:
        entrada = int(entrada)
        if 0 < entrada <= rango:
            return entrada
        else:
            print("\nOpcion invalida! Solo numeros en rango! Intenta de nuevo")
            pausa()
            return None
    except ValueError:
        print("\nOpcion invalida! Solo enteros! Intenta de nuevo")
        pausa()
        return None

def versus(campeones):
    peleadores=[]
    for i in range(1,3):
        while True:
            if i == 2:
                print (f"{peleadores[0].nombre:>25} VS ...\n")
            print(f"Elije los campeones que se enfrentaran: (Campeon {i})")
            for j in range(len(campeones)):
                numero = f"{j+1}."
                print(f"{numero:<3} {campeones[j].nombre}")
            opcion = input(f"Elije una opcion [1-{len(campeones)}]: ")
            limpiar_pantalla()
            opcion = validar_opcion(opcion,len(campeones))
            if opcion is not None:
                peleadores.append(campeones.pop(opcion-1))
                break
    limpiar_pantalla()
    return peleadores[0], peleadores[1]
           

def turno(pj, otro, vs, aturdido=False):
    if aturdido:
        print(f"{pj.nombre} esta aturdido y no puede atacar. Pierde turno")
    else:
        while True:
            titulo(*vs)
            estadisticas(*vs)
            print(f"Turno de {pj.nombre}")  
            habilidades_list=list(pj.habilidades)
            ancho = max(len(c) for c in habilidades_list) + 2
            for index, (key, value) in enumerate(pj.habilidades.items()):
                if value['efecto']==3:
                    print(f"{index+1}. {key:<{ancho}} Cura: {value['danio']:<4} | Mana: {value['costo']}")
                elif value['efecto']==2:
                    print(f"{index+1}. {key:<{ancho}} Daño: {value['danio']:<4} | Mana: {value['costo']:<4} (Aturdimiento)")
                elif value['efecto']==1:
                    print(f"{index+1}. {key:<{ancho}} Daño: {value['danio']:<4} | Mana: {value['costo']}")
            opcion = input("\nElije que deberia de hacer: ")
            opcion = validar_opcion(opcion,len(pj.habilidades))
        
            if opcion is not None:
                aturdido = pj.atacar(otro,habilidades_list[opcion-1])
                pj.recuperar_mana()
                return aturdido
                


            
def estadisticas(a,b): 
    stats= "ESTADISTICAS"
    print(f"{stats:>25}")
    ancho = max(len(a.nombre),len(b.nombre)) +3
    a_vida = f"Vida: {max(0,a.vida)}/{a.max_vida}"
    b_vida = f"Vida: {max(0,b.vida)}/{b.max_vida}"
    ancho_v = max(len(a_vida),len(b_vida)) +3
    
    print(f"{a.nombre:<{ancho}}{a_vida:<{ancho_v}} Mana: {a.mana}/{a.max_mana}")
    print(f"{b.nombre:<{ancho}}{b_vida:<{ancho_v}} Mana: {b.mana}/{b.max_mana}")
    print()

def titulo(a,b):
    print(f"{a.nombre:>25} VS {b.nombre}\n")



# EJECUCION DE CODIGO
reiniciar = True
while reiniciar:
    campeones = iniciar()
    limpiar_pantalla()
    a,b = versus(campeones)
    aturdido = False
    while a.alive() and b.alive():
        aturdido = turno(a,b,(a,b),aturdido)
        pausa()
        if not b.alive():
            titulo(a,b)
            estadisticas(a,b)
            print(f"{b.nombre} esta debil, pero logra dar un ultimo golpe...")
            b.atacar(a,ATAQUE_BASICO)
            pausa()
            break
        aturdido = turno(b,a,(a,b), aturdido)
        pausa()

   

    if a.vida>0:
        print(f"{b.nombre} ha sido derrotado!\n")
        print(f"Gana {a.nombre}\n")

    elif a.vida<=0 and b.vida<=0:
        print("Empate. Ambos caen derrotados\n")
 
    else:
        print(f"{a.nombre} ha sido derrotado!\n")
        print(f"Gana {b.nombre}\n")
    estadisticas(a,b)

    preguntando = True
    while preguntando:
        print("Quieres volver a jugar?")
        print("1. Si")
        print("2. No")
        opcion = input("Elije una opcion: [1-2]: ")
        opcion = validar_opcion(opcion,2)
        if opcion is not None:
            match opcion:
                case 1:
                    preguntando = False
                case 2:
                    preguntando = False
                    reiniciar = False
