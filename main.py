import random
from clases.jugador import Jugador
from clases.enemigo import Enemigo

def main():
    nombre_jugador = input('Bienvenido a la avantura en el espacio.\nPor favor ingresa tu nombre: ')
    jugador = Jugador(nombre_jugador)

    # Lista de instancias(objetos) de la clase Enemigo:
    enemigos = [
        Enemigo('Alien',50,10), 
        Enemigo('Robot', 30, 50), 
        Enemigo('Monstruo', 70, 15)
    ]

    enemigos_derrotados = []
    
    print('Comienza la aventura!')

    while True:
        enemigo_actual = random.choice(enemigos) # Elige aleatoriamente un enemigo entre los definidos
        if enemigo_actual in enemigos_derrotados:
            continue # saltea el while
        print(f'Te encuentras con un {enemigo_actual.nombre} en tu camino')

        while enemigo_actual.salud > 0:
            accion = input('Qué deseas hacer? (atacar/huir): '). lower() # lower para que pase todo a minusc

            if accion == 'atacar':
                dano_jugador = jugador.atacar()
                print(f'Has atacado al {enemigo_actual.nombre} y le has causado {dano_jugador} de daño')
                enemigo_actual.recibir_dano(dano_jugador)

                if enemigo_actual.salud > 0:
                    dano_enemigo = enemigo_actual.atacar()
                    print (f'El {enemigo_actual.nombre} te atacó y te causó {dano_enemigo} de dano')
                    jugador.recibir_dano(dano_enemigo)
            elif accion == 'huir':
                print('Has decidido huir del combate')
                break # Sale de la estructura actual

        if jugador.salud<=0:
            print('Has perdido la partida')
            break

        if enemigo_actual.salud <= 0 :
            enemigos_derrotados.append(enemigo_actual) # Agrego el enemido derrotado para que no me vuelva a aparecer al seguir ejecutando el programa
            enemigos.remove(enemigo_actual) # Saco al enemigo derrotado de la lista

        jugador.ganar_experiencia(20)

        continuar = input('Quieres seguir jugando? (SI/NO): ').upper()
        if continuar != 'SI':
            print('Gracias por jugar, nos vemos la próxima')
            break

        if not enemigos:
            print('Felicidades has derrotado a todos los enemigos!')
            break

if __name__ == '__main__': # Nos asegura que solo podemos ejecutar este script desde el programa principal
    main()        








