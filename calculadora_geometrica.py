print("CALCULADORA GEOMÉTRICA")

opcion = 0

while opcion != 10:
    print("\nMENÚ")
    print("1. Rectángulo")
    print("2. Triángulo")
    print("3. Círculo")
    print("4. Trapecio")
    print("5. Prisma rectangular")
    print("6. Cilindro")
    print("7. Esfera")
    print("8. Cono")
    print("9. Triángulo rectángulo")
    print("10. Salir")

    try:
        opcion = int(input("Elige una opción: "))
    except:
        print("Error: Debes ingresar un número.")
        continue

    # RECTÁNGULO
    if opcion == 1:
        try:
            base = float(input("Base: "))
            altura = float(input("Altura: "))
            if base <= 0 or altura <= 0:
                print("Error: valores deben ser positivos")
            else:
                area = base * altura
                perimetro = 2 * (base + altura)
                print("Área:", area)
                print("Perímetro:", perimetro)
        except:
            print("Error en los datos")

    # TRIÁNGULO
    elif opcion == 2:
        try:
            base = float(input("Base: "))
            altura = float(input("Altura: "))
            if base <= 0 or altura <= 0:
                print("Error: valores deben ser positivos")
            else:
                area = (base * altura) / 2
                print("Área:", area)
        except:
            print("Error en los datos")

    # CÍRCULO
    elif opcion == 3:
        try:
            radio = float(input("Radio: "))
            if radio <= 0:
                print("Error: debe ser positivo")
            else:
                pi = 3.1416
                area = pi * radio * radio
                print("Área:", area)
        except:
            print("Error en los datos")

    # TRAPECIO
    elif opcion == 4:
        try:
            base_mayor = float(input("Base mayor: "))
            base_menor = float(input("Base menor: "))
            altura = float(input("Altura: "))
            if base_mayor <= 0 or base_menor <= 0 or altura <= 0:
                print("Error: valores deben ser positivos")
            else:
                area = ((base_mayor + base_menor) * altura) / 2
                print("Área:", area)
        except:
            print("Error en los datos")

    # PRISMA RECTANGULAR
    elif opcion == 5:
        try:
            largo = float(input("Largo: "))
            ancho = float(input("Ancho: "))
            altura = float(input("Altura: "))
            if largo <= 0 or ancho <= 0 or altura <= 0:
                print("Error: valores deben ser positivos")
            else:
                volumen = largo * ancho * altura
                print("Volumen:", volumen)
        except:
            print("Error en los datos")

    # CILINDRO
    elif opcion == 6:
        try:
            radio = float(input("Radio: "))
            altura = float(input("Altura: "))
            if radio <= 0 or altura <= 0:
                print("Error: valores deben ser positivos")
            else:
                pi = 3.1416
                volumen = pi * radio * radio * altura
                print("Volumen:", volumen)
        except:
            print("Error en los datos")

    # ESFERA
    elif opcion == 7:
        try:
            radio = float(input("Radio: "))
            if radio <= 0:
                print("Error: debe ser positivo")
            else:
                pi = 3.1416
                volumen = (4/3) * pi * radio * radio * radio
                print("Volumen:", volumen)
        except:
            print("Error en los datos")

    # CONO
    elif opcion == 8:
        try:
            radio = float(input("Radio: "))
            altura = float(input("Altura: "))
            if radio <= 0 or altura <= 0:
                print("Error: valores deben ser positivos")
            else:
                pi = 3.1416
                volumen = (pi * radio * radio * altura) / 3
                print("Volumen:", volumen)
        except:
            print("Error en los datos")

    # TRIÁNGULO RECTÁNGULO
    elif opcion == 9:
        try:
            a = float(input("Cateto A: "))
            b = float(input("Cateto B: "))
            if a <= 0 or b <= 0:
                print("Error: valores deben ser positivos")
            else:
                hipotenusa = (a*a + b*b) ** 0.5
                print("Hipotenusa:", hipotenusa)
        except:
            print("Error en los datos")

    elif opcion == 10:
        print("Saliendo del programa... 👋")

    else:
        print("Opción no válida")