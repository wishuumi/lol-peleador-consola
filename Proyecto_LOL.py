import random
import os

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
        else:
            print(F"\n{self.nombre} no tiene mana! Pierdes el turno")

    def alive(self):
        return self.vida > 0

    
    def recuperar_mana(self):
        self.mana = min(self.max_mana,self.mana_regen+self.mana)
  
           

carpeta = os.path.dirname(os.path.abspath(__file__))
ruta = os.path.join(carpeta, "campeones.txt")
def iniciar():
    campeon_1 = Campeon(nombre="Ahri",max_vida=586, critico = 10, evasion = 25, max_mana = 450, mana_regen = 5,
                        habilidades = {"Auto-ataque": {"costo":0,"danio":53},
                                       "Orbe del Engaño": {"costo":55,"danio":40},
                                       "Fuego Zorruno":{"costo":30,"danio":50},
                                       "Encanto":{"costo":60,"danio":60},
                                       "Impulso Espiritual":{"costo":100,"danio":120}})
                                   
    campeon_2 = Campeon(nombre = "Syndra", max_vida = 575, critico = 20, evasion = 6, max_mana = 480, mana_regen = 10,
                        habilidades = {"Auto-ataque": {"costo":0,"danio":54},
                                       "Esfera Oscura": {"costo":40,"danio":70},
                                       "Fuerza de Voluntad":{"costo":60,"danio":70},
                                       "Dispersar a los Débiles":{"costo":50,"danio":70},
                                       "Poder Desatado":{"costo":100,"danio":90}})
    campeon_3 = Campeon(nombre = "Master Yi", max_vida = 640, critico = 5, evasion = 15, max_mana = 251, mana_regen = 15,
                        habilidades = {"Auto-ataque": {"costo":0,"danio":65},
                                       "Golpe Alfa": {"costo":50,"danio":25},
                                       "Meditación":{"costo":50 ,"danio":60},
                                       "Estilo Wuju":{"costo":0,"danio":18},
                                       "Imparable":{"costo":100,"danio":80}})
    campeones = [campeon_1,campeon_2,campeon_3]
    return campeones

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
                print(f"{j+1}. {campeones[j].nombre}")
            opcion = input(f"Elije una opcion [1-{len(campeones)}]: ")
            limpiar_pantalla()
            opcion = validar_opcion(opcion,len(campeones))
            if opcion is not None:
                peleadores.append(campeones.pop(opcion-1))
                break
    limpiar_pantalla()
    return peleadores[0], peleadores[1]
           

def turno(pj, otro, vs):
    while True:
        titulo(*vs)
        estadisticas(*vs)
        print(f"Turno de {pj.nombre}")  
        for index, (key, value) in enumerate(pj.habilidades.items()):
            print(f"{index+1}. {key:<25} Daño: {value['danio']:<4} | Mana: {value['costo']}")
        opcion = input("\nElije que deberia de hacer: ")
        opcion = validar_opcion(opcion,len(pj.habilidades))
        habilidades_list=list(pj.habilidades)
        if opcion is not None:
            pj.atacar(otro,habilidades_list[opcion-1])
            pj.recuperar_mana()
            break

            
def estadisticas(a,b): 
    stats= "ESTADISTICAS"
    print(f"{stats:>25}")
    ancho = max(len(a.nombre),len(b.nombre)) +3
    a_vida = f"Vida: {max(0,a.vida)}/{a.max_vida}"
    b_vida = f"Vida: {max(0,b.vida)}/{b.max_vida}"
    print(f"{a.nombre:<{ancho}}{a_vida:<15} Mana: {a.mana}/{a.max_mana}")
    print(f"{b.nombre:<{ancho}}{b_vida:<15} Mana: {b.mana}/{b.max_mana}")
    print()

def titulo(a,b):
    print(f"{a.nombre:>25} VS {b.nombre}\n")



# EJECUCION DE CODIGO
reiniciar = True
while reiniciar:
    campeones = iniciar()
    limpiar_pantalla()
    a,b = versus(campeones)

    while a.alive() and b.alive():
        turno(a,b,(a,b))
        pausa()
        if not b.alive():
            titulo(a,b)
            estadisticas(a,b)
            print(f"{b.nombre} esta debil, pero logra dar un ultimo golpe...")
            b.atacar(a,ATAQUE_BASICO)
            pausa()
            break
        turno(b,a,(a,b))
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
