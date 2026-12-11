def validar_codigo(codigo):
    return isinstance(codigo, str) and codigo.strip() != ""

def validar_nombre(nombre):
    return isinstance(nombre, str) and nombre.strip() != ""

def validar_tipo(tipo):
    return isinstance(tipo, str) and tipo.strip().lower() in (
        "aventura", "relax", "cultural"
    )

def validar_duracion(duracion_dias):
    return type(duracion_dias) is int and duracion_dias > 0

def validar_respuesta_sn(respuesta):
    return isinstance(respuesta, str) and respuesta.strip().lower() in ("s", "n")

def validar_ciudad(ciudad_base):
    return isinstance(ciudad_base, str) and ciudad_base.strip() != ""

def validar_precio(precio):
    return type(precio) is int and precio > 0

def validar_cupos(cupos):
    return type(cupos) is int and cupos >= 0

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")

def cupos_tipo(tipo, paquetes, oferta):
    total_cupos = 0
    tipo_buscado = tipo.strip().lower()

    for codigo, datos_paquete in paquetes.items():
        if datos_paquete[1].lower() == tipo_buscado:
            if codigo in oferta:
                total_cupos += oferta[codigo][1]

    print(f"El total de cupos disponibles es: {total_cupos}")

def busqueda_precio(p_min, p_max, paquetes, oferta):
    encontrados = []

    for codigo, datos_oferta in oferta.items():
        precio = datos_oferta[0]
        cupos = datos_oferta[1]

        if p_min <= precio <= p_max and cupos != 0 and codigo in paquetes:
            nombre = paquetes[codigo][0]
            encontrados.append(f"{nombre}--{codigo}")

    encontrados.sort(key=lambda elemento: elemento.split("--", 1)[0].lower())

    if encontrados:
        print("Los paquetes encontrados son:", encontrados)
    else:
        print("No hay paquetes en ese rango de precios.")

def buscar_codigo(codigo, oferta):
    codigo_buscado = codigo.strip().upper()

    for codigo_guardado in oferta:
        if codigo_guardado.upper() == codigo_buscado:
            return True

    return False

def actualizar_precio(codigo, nuevo_precio, oferta):
    codigo_buscado = codigo.strip().upper()

    if buscar_codigo(codigo_buscado, oferta):
        for codigo_guardado in oferta:
            if codigo_guardado.upper() == codigo_buscado:
                oferta[codigo_guardado][0] = nuevo_precio
                return True

    return False

def agregar_paquete(
    codigo, nombre, tipo, duracion_dias, incluye_vuelo, incluye_guia,
    ciudad_base, precio, cupos, paquetes, oferta
):
    codigo_limpio = codigo.strip().upper()

    if buscar_codigo(codigo_limpio, oferta):
        return False

    paquetes[codigo_limpio] = [
        nombre.strip(),
        tipo.strip().lower(),
        duracion_dias,
        incluye_vuelo,
        incluye_guia,
        ciudad_base.strip()
    ]
    oferta[codigo_limpio] = [precio, cupos]
    return True

def eliminar_paquete(codigo, paquetes, oferta):
    codigo_buscado = codigo.strip().upper()

    if buscar_codigo(codigo_buscado, oferta):
        for codigo_guardado in list(oferta.keys()):
            if codigo_guardado.upper() == codigo_buscado:
                del oferta[codigo_guardado]
                del paquetes[codigo_guardado]
                return True

    return False

def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debe ingresar valores enteros")

def leer_respuesta_sn(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()
        if validar_respuesta_sn(respuesta):
            return respuesta
        print("Debe ingresar 's' o 'n'.")

def ejecutar_busqueda_precio(paquetes, oferta):
    while True:
        try:
            p_min = int(input("Ingrese precio minimo: "))
            p_max = int(input("Ingrese precio maximo: "))
        except ValueError:
            print("Debe ingresar valores enteros")
            continue

        if p_min < 0 or p_max < 0:
            print("Los precios deben ser mayores o iguales a cero.")
            continue

        if p_min > p_max:
            print("El precio minimo debe ser menor o igual al maximo.")
            continue

        busqueda_precio(p_min, p_max, paquetes, oferta)
        return

def ejecutar_actualizacion(paquetes, oferta):
    while True:
        codigo = input("Ingrese codigo del paquete: ").strip()
        nuevo_precio = leer_entero("Ingrese nuevo precio: ")

        while nuevo_precio <= 0:
            print("El nuevo precio debe ser un entero positivo.")
            nuevo_precio = leer_entero("Ingrese nuevo precio: ")

        if actualizar_precio(codigo, nuevo_precio, oferta):
            print("Precio actualizado")
        else:
            print("El codigo no existe")

        continuar = leer_respuesta_sn(
            "¿Desea actualizar otro precio (s/n)?: "
        )
        if continuar == "n":
            return

def ejecutar_agregar_paquete(paquetes, oferta):
    codigo = input("Ingrese codigo del paquete: ")
    nombre = input("Ingrese nombre del paquete: ")
    tipo = input("Ingrese tipo (aventura/relax/cultural): ")

    duracion_texto = input("Ingrese duracion (dias): ")
    try:
        duracion_dias = int(duracion_texto)
    except ValueError:
        duracion_dias = None

    vuelo = input("¿Incluye vuelo? (s/n): ")
    guia = input("¿Incluye guia turistico? (s/n): ")
    ciudad_base = input("Ingrese ciudad base: ")

    precio_texto = input("Ingrese precio: ")
    try:
        precio = int(precio_texto)
    except ValueError:
        precio = None

    cupos_texto = input("Ingrese cupos: ")
    try:
        cupos = int(cupos_texto)
    except ValueError:
        cupos = None

    codigo_valido = validar_codigo(codigo)
    nombre_valido = validar_nombre(nombre)
    tipo_valido = validar_tipo(tipo)
    duracion_valida = validar_duracion(duracion_dias)
    vuelo_valido = validar_respuesta_sn(vuelo)
    guia_valida = validar_respuesta_sn(guia)
    ciudad_valida = validar_ciudad(ciudad_base)
    precio_valido = validar_precio(precio)
    cupos_validos = validar_cupos(cupos)

    codigo_no_existe = (
        codigo_valido
        and not buscar_codigo(codigo.strip().upper(), oferta)
        and codigo.strip().upper() not in
        (clave.upper() for clave in paquetes)
    )

    todos_validos = all((
        codigo_valido,
        codigo_no_existe,
        nombre_valido,
        tipo_valido,
        duracion_valida,
        vuelo_valido,
        guia_valido,
        ciudad_valida,
        precio_valido,
        cupos_validos
    ))

    if not codigo_valido:
        print("Error: el codigo no puede estar vacio.")
    elif not codigo_no_existe:
        print("Error: el codigo ya existe.")
    if not nombre_valido:
        print("Error: el nombre no puede estar vacio.")
    if not tipo_valido:
        print("Error: el tipo debe ser aventura, relax o cultural.")
    if not duracion_valida:
        print("Error: la duracion debe ser un entero mayor que cero.")
    if not vuelo_valido:
        print("Error: incluye vuelo debe ser s o n.")
    if not guia_valida:
        print("Error: incluye guia debe ser s o n.")
    if not ciudad_valida:
        print("Error: la ciudad base no puede estar vacia.")
    if not precio_valido:
        print("Error: el precio debe ser un entero mayor que cero.")
    if not cupos_validos:
        print("Error: los cupos deben ser un entero mayor o igual a cero.")

    if not todos_validos:
        print("El paquete no fue registrado.")
        return

    resultado = agregar_paquete(
        codigo, nombre, tipo, duracion_dias,
        vuelo.strip().lower() == "s",
        guia.strip().lower() == "s",
        ciudad_base, precio, cupos, paquetes, oferta
    )

    if resultado:
        print("Paquete agregado")
    else:
        print("El codigo ya existe")

def ejecutar_eliminacion(paquetes, oferta):
    codigo = input("Ingrese codigo del paquete: ")

    if eliminar_paquete(codigo, paquetes, oferta):
        print("Paquete eliminado")
    else:
        print("El codigo no existe")

def main():
    paquetes = {
        "TW001": ["Caribe Express", "relax", 7, True, False, "Santiago"],
        "TW002": ["Aventura Patagonia", "aventura", 10, False, True, "Puerto Montt"],
        "TW003": ["Europa Cultural", "cultural", 15, True, True, "Santiago"],
        "TW004": ["Altiplano Trek", "aventura", 8, False, True, "Arica"],
        "TW005": ["Playa Relax", "relax", 5, True, False, "La Serena"],
        "TW006": ["Santiago Historico", "cultural", 3, False, True, "Santiago"]
    }

    oferta = {
        "TW001": [850000, 20],
        "TW002": [620000, 12],
        "TW003": [2990000, 0],
        "TW004": [480000, 8],
        "TW005": [390000, 15],
        "TW006": [180000, 25]
    }

    while True:
        print("\n========== MENU PRINCIPAL ==========")
        print("1. Cupos por tipo de paquete")
        print("2. Busqueda de paquetes por rango de precio")
        print("3. Actualizar precio de paquete")
        print("4. Agregar paquete")
        print("5. Eliminar paquete")
        print("6. Salir")
        print("====================================")

        opcion = leer_opcion()

        if opcion == 1:
            tipo = input("Ingrese tipo de paquete a consultar: ")
            cupos_tipo(tipo, paquetes, oferta)

        elif opcion == 2:
            ejecutar_busqueda_precio(paquetes, oferta)

        elif opcion == 3:
            ejecutar_actualizacion(paquetes, oferta)

        elif opcion == 4:
            ejecutar_agregar_paquete(paquetes, oferta)

        elif opcion == 5:
            ejecutar_eliminacion(paquetes, oferta)

        elif opcion == 6:
            print("Programa finalizado.")
            break

if __name__ == "__main__":
    main()
