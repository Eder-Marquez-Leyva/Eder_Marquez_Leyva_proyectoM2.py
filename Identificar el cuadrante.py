# Pedimos que ingrese las coordenadas X  Y
x = float(input("Ingrese X: "))
y = float(input("Ingrese Y: "))

# Primero, verificamos que ninguna coordenada sea 0
# de lo contrario,mostrara el mensaje "Error: Ninguna coordenada puede ser 0."
if x == 0 or y == 0:
    print("Error: Ninguna coordenada puede ser 0.")
else:

#Pasamos a identificar el cuadrante 

    #Si X es masyor a 0 y Y es mayor a 0, Su cuadrante es I 
    if x > 0 and y > 0:
        print("El punto se encuentra en el cuadrante I")
    
    #Si X es menor a 0 y Y es mayor a 0, Su cuadrante es II
    elif x < 0 and y > 0:
        print("El punto se encuentra en el cuadrante II")
    
    #Si X es menor a 0 y Y es menor a 0, Su cuadrante es III
    elif x < 0 and y < 0:
        print("El punto se encuentra en el cuadrante III")
    
    #Si X es mayor a 0 y Y es menor a 0, Su cuadrante es IV
    elif x > 0 and y < 0:
        print("El punto se encuentra en el cuadrante IV")