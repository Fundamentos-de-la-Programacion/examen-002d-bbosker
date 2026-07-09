#StyleShop

def validar_codigo(codigo,prendas,bodega):
    if not codigo or codigo.strip() == "":
        return False
    codigo_norm = codigo.strip().upper()

    for key in prendas:
        if key.upper() == codigo_norm:
            return False
        for key in bodega:
            if key.upper() == codigo_norm:
                return False
            return True
        
        def validar_nombre(nombre):
            return nombre is not None and nombre.strip() != ""
        
        def validar_categoria(categoria):
            return categoria is not None and categoria.strip() != ""
        
        def validar_talla(talla):
            return talla is not None and talla.strip() != ""
        
        def validar_color(color):
            return color is not None and color.strip() != ""
        
        def validar_material(material):
            return material is not None and material.strip() != ""
        
        def validar_unisex(respuesta):
            return respuesta.strip().lower() in ('s', 'n')
        
        def validar_precio(precio_str):
            try:
                precio = int(precio_str)
                return precio > 0
            except ValueError:
                return False
            
        def validar_unidades(unidades_str):
            try:
                unidades = int(unidades_str)
                return unidades >= 0
            except ValueError:
                return False
            
        def leer_opcion():
            while True:
                 try:
                    opcion = int(input("ingrese opcion: "))
                    if 1 <= opcion <= 6:
                        return opcion
                    else:
                        print("Debe seleccionar una opcion valida")
                 except ValueError:
                     print("Debe selecionar una opcion valida")

def unidades_categoria(categoria,prendas,bodega):
    categoria_norm = categoria.strip().lower()
    total = 0
    for codigo,datos in prendas.items():
        if datos[1].strip().lower() ==categoria_norm:
            if codigo in bodega:
                total += bodega[codigo][1]
                print(f"El total de unidades disponibles es: {total}")

def busqueda_precio(p_min,p_max,prendas,bodega):
    encontrados = []
    for codigo in bodega.items():
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        if p_min <= precio <= p_max and unidades > 0:
            if codigo in prendas:
                nombre = prendas[codigo][0]

                encontrados.append(f"{nombre}- {codigo}")
                if encontrados:
                    encontrados.sort()
                    print("las prendas encontradas son:",encontrados)
                else:
                    print("no hay prendas en ese rango de precios.")

                    def buscar_codigo(codigo,bodega):
                        codigo_norm =codigo.strip().upper()
                        if codigo_norm in bodega:
                            return codigo_norm
                        for key in bodega:
                            if key.upper() == codigo_norm:
                                return key
                            return None
                        def actualizar_precio(codigo,nuevo_precio,bodega):
                            clave = buscar_codigo(codigo,bodega)
                            if clave is not None:
                                bodega[clave][0] = nuevo_precio
                                return True
                            return False
                        
                        def agregar_prenda(codigo,nombre,categoria,talla,color,material,es_unisex,precio,unidades,prendas,bodega):
                            codigo_norm = codigo.strip().upper()
                            if codigo_norm in prendas or codigo_norm in bodega :
                                return False
                            
                            prendas[codigo_norm] = [nombre.strip(),es_unisex],bodega[codigo_norm] = [precio,unidades]
                            return True
                        def eliminar_prenda(codigo,prendas,bodega):
                            clave = buscar_codigo(codigo,bodega)
                            if clave is not None:
                                del prendas[clave]
                                del bodega[clave]
                                return True
                            return False
                        
                        def main():
                            prendas = {
'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
                            }

                            bodega = {
'S001': [7990, 12],
'S002': [19990, 0],
'S003': [29990, 3],
'S004': [24990, 6],
'S005': [17990, 8],
'S006': [14990, 2]
                            }
                            while True:
                                print("\n MENU PRINCIPAL")
                                print("1. Unidades por categoria")
                                print("2. Busqueda de prendas por rango de precio")
                                print("4. Agregar prenda")
                                print("5. Eliminar prenda")
                                print("6. Salir")

                                opcion = leer_opcion()

                                if opcion == 1:
                                    categoria = input("Ingrese categoria a consultar: ")
                                    unidades_categoria(categoria,prendas,bodega)
                                elif opcion == 2:
                                    while True:
                                        try:
                                            p_min =input("ingrese precio minimo: ")
                                            p_max = input("ingrese precio maximo: ")
                                            p_min = int(p_min_str)
                                            p_max = int(p_max_str)
                                            if p_min < 0 or p_max < o or p_min > p_max:
                                                print("Debe ingresar valores validos")
                                                continue
                                            break
                                        except ValueError:
                                            print("Debe ingresar valores validos")
                                            busqueda_precio(p_min,p_max,prendas,bodega)
                                  elif opcion == 3:
                                            while True:
                                            codigo = input("ingrese codigo de la prenda: ").strip()
                                        if codigo == "":
                                            print ("El codigo no puede estar vacio")
                                            continue

                                        try:
                                            nuevo_precio = int(input("ingrese nuevo precio: "))
                                            if nuevo_precio <= 0:
                                                print("El precio debe ser un numero entero mayor que cero")
                                                continue

                                            if actualizar_precio(codigo,nuevo_precio,bodega):
                                                print("precio actualizado")
                                            else:
                                                print("El codigo no existe")

                                                while True:
                                                    respuesta = input("Desea actualizar otro precio (s/n?: ").strip().lower()
                                                    if respuesta in('s','n'):
                                                        break
                                                    print("Debe ingresar 's'o 'n")
                                             if respuesta == 'n':
                                                          break
                                            |elif opcion == 4:
                                 codigo = input("ingrese codigo de la prenda: ").strip()
                                nombre = input("ingrese nombre: ").strip()
                                categoria = input("ingrese categoria: ").strip()
                                talla = input("ingrese talla: ").strip()
                                color = input("ingrese color: ").strip()
                                material = input("ingrese material: ").strip()
                                respuesta_unisex = input("Es unisex?(s/n): ").strip()
                                precio_str = input("ingrese el precio: ").strip()
                                unidades _str = input ("ingrese unidades: ").strip()

                                val_codigo = validar_codigo (codigo,prendas,bodega)
                                val_nombre = validar_nombre(nombre)
                                val_categoria = validar_categoria(categoria)
                                val_talla = validar_talla(talla)
                                val_color = validar_color(color)
                                val_material = validar_material(material)
                                valunisex = validar_unisex(respuesta_unisex)
                                val_precio = validar_precio(precio_str)
                                val_unidades = validar_unidades(unidades_str)

                                if all([val_codigo,val_nombre,val_categoria,vañ_talla,val_color,val_material,val_unisex,val_precio,val_unidades]):
                                     
                                     es_unisex = resúesta_unisex.strip().lower() == 's'
                                     precio = int(precio_str)
                                     unidades = int(unidades_str)
                                     if agregar_prenda(codigo,nombre,categoria,talla,color,material,es_unisex,precio,unidades,prendas,bodega):
                                          print("prenda agregada")
                                     else:
                                          print("el codigo ya existe")
                                   else:
print("datos invalidos,no se registro la prenda")
elif opcion == 5:
codigo = input("ingrese codigo d ela prenda: ").strip()
if eliminar_prenda(codigo,prendas,bodega):
     print("prenda eliminada")
else:
     print("el codigo no existe")
elif opcion == 6:
print("programa finalizado")
break
if __name__ == "__main__":
     main()




                        

 


