from operaciones import sumar, restar, multi, dividir, porcentaje




encendida=1

while encendida >0:
    print("==== Calculadora ====")
    print("""
    1. Suma
    2. Resta
    3. Multiplicación
    4. División
    5. Porcentaje

    0. Salir
    """)
        

        
    try:
        opcion = int(input("Ingresa una opción: "))

        if opcion == 0:
            print("BYE BYE")
            encendida = 0
            break
        
        n1 = float(input("Ingresa un número: "))
        n2 = float(input("Ingresa un segundo número: "))

        match opcion:

            case 1:                   
                print("")
                print("RESULTADO: ")
                print(sumar(n1, n2))
    
            case 2:
                print("")
                print("RESULTADO: ")
                print(restar(n1, n2))
            case 3:
                print("")
                print("RESULTADO: ")
                print(multi(n1, n2))
            case 4:
                print("")
                print("RESULTADO: ")
                print(dividir(n1, n2))
            case 5:
                print("")
                print("RESULTADO: ")
                print(porcentaje(n1, n2))
    except ValueError:
        print("ERROR: Debe ingresar valores numéricos.")

