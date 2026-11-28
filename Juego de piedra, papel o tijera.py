print("¡Bienvenido al juego de Piedra, Papel o Tijera!")
jugar_otra_vez = "si" 
while jugar_otra_vez == "si":
    while True:
        print("""elige una opción
    1 = Piedra
    2 = Papel
    3 = Tijera""")
        opcion_usuario = input("> ")  
        if opcion_usuario == "1" or opcion_usuario == "2" or opcion_usuario == "3":   
            break
        else:
            print("Error, Ingrese 1, 2 o 3")
            print("")
 
    import random
    opcion_maquina = str(random.randint(1, 3))
    
            
    if opcion_usuario == "1":
        texto_usuario = "Piedra"
    elif opcion_usuario == "2":
        texto_usuario = "Papel"
    else: texto_usuario = "Tijera"
    
    if opcion_maquina == "1":
        texto_maquina = "Piedra"
    elif opcion_maquina == "2":
        texto_maquina = "Papel"
    else: texto_maquina = "Tijera"
        
    
        
    if opcion_usuario == opcion_maquina:
        print("Tu =", texto_usuario, "vs", texto_maquina)
        print("Empate")
        
    elif ((opcion_usuario == "1" and opcion_maquina == "3" ) or
        (opcion_usuario == "2" and opcion_maquina == "1") or
        (opcion_usuario == "3" and opcion_maquina == "2")):
        print("Tu =", texto_usuario, "vs", texto_maquina)
        print("¡Has Ganado!")
        
    else: 
         print("Tu =", texto_usuario, "vs", texto_maquina)
         print("Has perdido")
     
    while True:
        print("¿jugar otra vez?")
        jugar_otra_vez = input("ingrese si o no? >").lower()
        if jugar_otra_vez == "si" or jugar_otra_vez == "no":
           break
        else:
            print("Error, Ingrese si o no")
print("Fin del juego")
    