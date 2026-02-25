cantidad_personas= int(input ("¿Cuantas personas desea registrar?: "))

for i in range (cantidad_personas):
    nombre = input("Ingrese el nombre: ") 
    edad = int(input("Ingrese su edad: "))
    conocimiento = bool(input("¿Tiene conocimientos básicos de computación? (si/no): "))
    verificar = True
    while verificar:
        if edad < 0:
            edad = int (input("por favor introduzca una edad valida:"))
        else: 
            verificar = False

            if edad >=15 and conocimiento == "si":
                print ("puede participar en el taller")
            else: 
                print("No cumple los requisitos ")
print ("Proceso finalizado")