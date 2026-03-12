print ("calculador de volumen maximo ")

largo = float(input("Largo del carton: "))
ancho = float(input("Ancho del carton: "))

mejor_h = 0
mayor_vol = 0
h_max = min(largo, ancho) / 2

for i in range(int(h_max * 100)):
    h = i / 10
    
    vol = (largo - 2*h) * (ancho - 2*h) * h
    
    if vol > mayor_vol:
        mayor_vol = vol
        mejor_h = h

print ("Altura:", round(mejor_h,2), "cm")
print ("Volumen máximo:", round(mayor_vol,2), "cm")