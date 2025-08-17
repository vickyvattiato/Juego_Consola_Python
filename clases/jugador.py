import random


class Jugador:
    def __init__(self,nombre):
        self.nombre = nombre
        self.salud = 100
        self.nivel = 1
        self.experiencia = 0

    def atacar(self):
        return random.randint(10,20) * self.nivel # da un nro aleatorio entero entre 10 y 20 y lo
        # multiplica por el nivel para que cuanto mayor sea el nivel mayor el daño

    def recibir_dano(self,dano): # daño
        self.salud -= dano # a la salud se le resta el sano del ataque
        if self.salud <= 0:
            print(f'{self.nombre} ha muerto. GAME OVER')
        else:
            print(f'Te quedan {self.salud} puntos de vida')

    def ganar_experiencia(self,experiencia):
        print (f'{self.nombre} ha ganado {experiencia} puntos de experiencia')
        self.experiencia += experiencia 
        if self.experiencia>=100:
            self.nivel += 1
            self.experiencia = 0
            print(f'{self.nombre} ha subido de nivel a {self.nivel}')