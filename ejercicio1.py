# ---------------------------------------------------------------------------------------
# funciones
def menu_principal():
        print("============ MENU PRINCIPAL =============")
        print("1. Cupos por tipo de plan")
        print("2. Busqueda de planes por rango de precio")
        print("3. Actualizar precio del plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("==========================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese una opcion: "))
            if opcion >= 0 or opcion < 5:
                return
            else:
                print("valor invalido: debe seleccionar una opcion valida")
                raise ValueError
        except ValueError:
            print("valor invalido: debe seleccionar una opcion valida")

def nombre_plan():
    while True:
        try:
            NPlan = input("ingrese el nombre de su plan: ")
            NPlan = NPlan.string()
            if NPlan == "":
                print("valor invalido, ingrese el nombre de su plan, sin espacios u valor vacio")
            else:
                raise ValueError
        except ValueError:
            print("valor invalido, ingrese el nombre de su plan, sin espacios u valor vacio")

def tipo_plan():
    while True:
        try:
            TPlan = input("ingrese su tipo de plan: ")
            TPlan = TPlan.string()
            TPlan = TPlan.lower()
            if TPlan == "mensual" or TPlan == "trimestral" or TPlan == "anual":
                print("")
            else:
                print("Valor Invalido: el tipo de plan debe ser: mensual, trimestral, o anual. intente de nuevo")
                raise ValueError
        except ValueError:
            print("Valor invalido: el tipo de plan debe ser: mensual, trimestral, o anual. intente de nuevo")

def duracion_meses():
    while True:
        try:
            DMeses = int(input("ingrese la duracion de su plan en meses: "))
            if DMeses == "" or DMeses >= 0:
                print("valor invalido: el valor ingresado debe ser mayor a 0")
            else:
                raise ValueError
        except ValueError:
            print("valor invalido: el valor ingresado debe ser mayor a 0")

def acceso_piscina():
    while True:
        try:
            APis = input("ingrese si su plan incluye acceso a piscina. s/n: ")
            APis = APis.lower()
            if APis == "s":
                APis = True
            elif APis == "n":
                APis = False
            else:
                raise ValueError
        except ValueError:
            print("valor invalido, ingrese S o N")

def incluye_clases():
    while True:
        try:
            InclC = input("ingrese si su plan incluye clases grupales. s/n: ")
            InclC= InclC.lower()
            if InclC == "s":
                InclC = True
            elif InclC == "n":
                InclC = False
            else:
                raise ValueError
        except ValueError:
            print("valor invalido, ingrese S o N")

def horario():
    while True:
        try:
            Hor = int(input("ingrese el horario disponible del plan: "))
            if Hor == "" or Hor >= 0:
                print("valor invalido: el valor ingresado debe ser mayor a 0")
            else:
                raise ValueError
        except ValueError:
            print("valor invalido: el valor ingresado debe ser mayor a 0")

def precio():
    while True:
        try:
            precio = int(input("ingrese el precio del plan en pesos chilenos: "))
            if precio >= 0:
                print("valor invalido: su valor debe ser mayor a 0")
            else:
                raise ValueError
        except ValueError:
            print("valor invalido: su valor debe ser mayor a 0")

def cupos():
    while True:
        try:
            cupos = int(input("ingrese la cantidad de cupos disponibles: "))
            if cupos > -1:
                print("valor invalido: su valor debe ser un numero entero mayor a 0")
            else:
                raise ValueError
        except ValueError:
            print("valor invalido: su valor debe ser un numero entero mayor a 0")

def cupos_tipo(tipo):
    while True:
        try:
            tipo = input("ingrese el tipo de plan")
            tipo = tipo.lower()
            if tipo == "mensual" or tipo == "trimestral" or tipo == "anual":
                resultado = planes.index(tipo)
                print(resultado)
            else:
                raise ValueError
        except ValueError:
            print("valor invalido: debe ingresar el tipo de plan como mensual, trimestral o anual.")

def buscar_codigo(codigo):
    inscripciones.index(codigo)
    if codigo in inscripciones() and codigo in precio():
        return True
    else:
        return False

def eliminar_plan(codigo):
    buscar_codigo(codigo)
    if codigo in inscripciones() and codigo in precio():
        for i in range inscripciones.pop(codigo) and codigo in precio.pop()
        return True
    else:
        return False

actualizar_precio(codigo, nuevo_precio):
    buscar_codigo(codigo)
    if codigo in inscripciones() and codigo in precio():
        for i in range inscripciones.refresh(codigo) and codigo in precio.refresh()
        return True
    else:
        return False
# ---------------------------------------------------------------------------------------

# ---------------------------------------------------------------------------------------
# diccionarios
planes = {
    'F001': [],
    'F002': [],
    'F003': [],
    'F004': [],
    'F005': [],
    'F006': [],
    'F007': [],
    'F008': [],
    }

inscripciones = {
    'F001': [],
    'F002': [],
    'F003': [],
    'F004': [],
    'F005': [],
    'F006': [],
    'F007': [],
    'F008': [],
    }
# ---------------------------------------------------------------------------------------

# ---------------------------------------------------------------------------------------
# codigo principal
opcion = 0
continuar = True
while continuar:
    menu_principal()
    opcion = leer_opcion()

    if opcion == 1:
        cupos_tipo()

    elif opcion == 2:
        PMX = None
        PMN = None
        inscripciones()
        while PMX is None or PMN is None:
            try:
                PMX = int(input("ingrese el precio minimo: ")
                PMN = int(input("ingrese el precio maximo: ")
            except ValueError:
                print("debe ingresar valores que sean validos")
                PMX = None
                PMN = None
        precio(PMX, PMN)

    elif opcion == 3:
        while repetir:
            codigo = input("ingrese su codigo de membresia)
            buscar_codigo(codigo)
            Op = input("codigo actualizado, desea actualizar otro codigo? s/n: ")
            Op = Op.lower()
            if Op == "s":
                repetir = True
            elif Op == "n":
                repetir = False
            else:
                return

    elif opcion == 4:
        nombre_plan(nombre)
        tipo_plan(tipo)
        duracion_meses(duracion)
        acceso_piscina(accesopiscina)
        incluye_clases(incluyeclases)
        horario(horario)
        precio(precio)
        cupos(cupos)
        agregar_plan(nombre, tipo, duracion, accesopiscina, incluyeclases, horario, precio, cupos):
            print("datos agregados.")

    elif opcion == 5:
        codigo = input("ingrese el codigo de su plan")
        buscar_codigo(codigo)
        eliminar_plan()

    else:
        print("programa finalizado")
