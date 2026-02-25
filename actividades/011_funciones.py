"""
Actividad: Práctica Python DAM – Mini Amazon (Loops y Funciones)
Gestión de pedidos de comercio electrónico
"""

# Datos iniciales proporcionados
CATALOGO = {
    "A001": {"nombre": "Teclado Mecánico", "precio": 49.99, "stock": 10, "peso_kg": 0.9},
    "A002": {"nombre": "Ratón Gaming", "precio": 25.50, "stock": 5, "peso_kg": 0.2},
    "A003": {"nombre": "Monitor 24\"", "precio": 149.00, "stock": 3, "peso_kg": 3.5},
    "A004": {"nombre": "Auriculares", "precio": 35.99, "stock": 0, "peso_kg": 0.4},
    "A005": {"nombre": "Webcam HD", "precio": 39.90, "stock": 7, "peso_kg": 0.3},
}

CODIGOS_PROMO = {
    "ENVIOFREE": {"tipo": "envio", "descuento": 1.0},
    "DESC10": {"tipo": "total", "descuento": 0.10},
}

# Variables globales para tracking de pedidos
pedidos_confirmados = []
pedidos_cancelados = []
productos_vendidos = {}  # {codigo: cantidad_total}


def mostrar_catalogo(catalogo):
    """
    Muestra el catálogo completo de productos con su información.
    """
    print("\n" + "="*60)
    print("CATÁLOGO DE PRODUCTOS")
    print("="*60)
    
    for codigo, datos in catalogo.items():
        print(f"Código: {codigo}")
        print(f"  Nombre: {datos['nombre']}")
        print(f"  Precio: {datos['precio']:.2f}€")
        print(f"  Stock: {datos['stock']} unidades")
        print(f"  Peso: {datos['peso_kg']} kg")
        print("-" * 60)


def validar_codigo_producto(catalogo, codigo):
    """
    Valida si un código de producto existe en el catálogo.
    Usa for-else para validar.
    
    Args:
        catalogo: Diccionario con los productos
        codigo: Código del producto a validar
        
    Returns:
        bool: True si el código existe, False en caso contrario
    """
    for clave in catalogo.keys():
        if clave == codigo:
            return True
    else:
        # Se ejecuta si el for termina sin encontrar el código
        return False


def agregar_al_carrito(carrito, catalogo, codigo, cantidad):
    """
    Agrega un producto al carrito si hay stock suficiente.
    
    Args:
        carrito: Diccionario del carrito actual
        catalogo: Diccionario de productos
        codigo: Código del producto
        cantidad: Cantidad a agregar
        
    Returns:
        bool: True si se agregó correctamente, False si no hay stock
    """
    # Validar que el código exista
    if not validar_codigo_producto(catalogo, codigo):
        print(f"❌ El código {codigo} no existe en el catálogo.")
        return False
    
    # Verificar stock
    if catalogo[codigo]["stock"] < cantidad:
        print(f"❌ Stock insuficiente. Solo hay {catalogo[codigo]['stock']} unidades disponibles.")
        return False
    
    # Agregar al carrito
    if codigo in carrito:
        carrito[codigo] += cantidad
    else:
        carrito[codigo] = cantidad
    
    print(f"✅ {cantidad}x {catalogo[codigo]['nombre']} agregado(s) al carrito.")
    return True


def quitar_del_carrito(carrito, codigo, cantidad):
    """
    Quita un producto del carrito.
    
    Args:
        carrito: Diccionario del carrito actual
        codigo: Código del producto
        cantidad: Cantidad a quitar
    """
    if codigo not in carrito:
        print(f"❌ El producto {codigo} no está en el carrito.")
        return False
    
    if cantidad >= carrito[codigo]:
        # Eliminar completamente
        del carrito[codigo]
        print(f"✅ Producto eliminado del carrito.")
    else:
        # Reducir cantidad
        carrito[codigo] -= cantidad
        print(f"✅ Se quitaron {cantidad} unidades del carrito.")
    
    return True


def mostrar_carrito(carrito, catalogo):
    """
    Muestra el contenido actual del carrito.
    """
    if not carrito:
        print("\n🛒 El carrito está vacío.")
        return
    
    print("\n" + "="*60)
    print("TU CARRITO")
    print("="*60)
    
    for codigo, cantidad in carrito.items():
        producto = catalogo[codigo]
        subtotal = producto["precio"] * cantidad
        print(f"{producto['nombre']} (x{cantidad})")
        print(f"  Precio unitario: {producto['precio']:.2f}€")
        print(f"  Subtotal: {subtotal:.2f}€")
        print("-" * 60)


def calcular_totales(carrito, catalogo, iva=0.21):
    """
    Calcula los totales del carrito incluyendo IVA.
    
    Args:
        carrito: Diccionario del carrito
        catalogo: Diccionario de productos
        iva: Porcentaje de IVA (por defecto 0.21 = 21%)
        
    Returns:
        dict: Diccionario con subtotal, iva_aplicado, total y peso_total
    """
    subtotal = 0
    peso_total = 0
    
    for codigo, cantidad in carrito.items():
        producto = catalogo[codigo]
        subtotal += producto["precio"] * cantidad
        peso_total += producto["peso_kg"] * cantidad
    
    iva_aplicado = subtotal * iva
    total = subtotal + iva_aplicado
    
    return {
        "subtotal": subtotal,
        "iva_aplicado": iva_aplicado,
        "total": total,
        "peso_total": peso_total
    }


def calcular_envio(peso_total, zona="PENINSULA"):
    """
    Calcula el coste de envío según el peso y la zona.
    
    Args:
        peso_total: Peso total del pedido en kg
        zona: Zona de envío (PENINSULA, BALEARES, CANARIAS)
        
    Returns:
        float: Coste del envío
    """
    # Tarifas base por zona
    tarifas = {
        "PENINSULA": 5.0,
        "BALEARES": 10.0,
        "CANARIAS": 15.0
    }
    
    tarifa_base = tarifas.get(zona.upper(), 5.0)
    
    # Añadir coste adicional por peso
    if peso_total > 5:
        tarifa_base += (peso_total - 5) * 2  # 2€ por cada kg extra
    
    return tarifa_base


def aplicar_promos(total, envio, *codigos):
    """
    Aplica códigos promocionales al pedido.
    
    Args:
        total: Total del pedido
        envio: Coste del envío
        *codigos: Códigos promocionales a aplicar
        
    Returns:
        tuple: (nuevo_total, nuevo_envio, descuento_aplicado)
    """
    descuento_total = 0
    descuento_envio = 0
    
    for codigo in codigos:
        if codigo in CODIGOS_PROMO:
            promo = CODIGOS_PROMO[codigo]
            
            if promo["tipo"] == "envio":
                # Descuento en envío
                descuento_envio += envio * promo["descuento"]
                print(f"✅ Código '{codigo}' aplicado: Envío gratis")
            elif promo["tipo"] == "total":
                # Descuento en total
                descuento_total += total * promo["descuento"]
                print(f"✅ Código '{codigo}' aplicado: {promo['descuento']*100}% de descuento")
        else:
            print(f"❌ Código '{codigo}' no válido")
    
    nuevo_total = total - descuento_total
    nuevo_envio = envio - descuento_envio
    
    return (nuevo_total, nuevo_envio, descuento_total + descuento_envio)


def confirmar_pedido(carrito, catalogo):
    """
    Muestra resumen del pedido y solicita confirmación.
    Si se confirma, descuenta el stock y guarda el pedido.
    """
    if not carrito:
        print("\n❌ El carrito está vacío. No hay nada que confirmar.")
        return
    
    # Calcular totales
    totales = calcular_totales(carrito, catalogo)
    
    # Solicitar zona de envío
    print("\nZonas disponibles: PENINSULA, BALEARES, CANARIAS")
    zona = input("Introduce tu zona de envío (PENINSULA por defecto): ").strip().upper()
    if not zona:
        zona = "PENINSULA"
    
    envio = calcular_envio(totales["peso_total"], zona)
    
    # Solicitar códigos promocionales
    print("\nCódigos promocionales disponibles: ENVIOFREE, DESC10")
    codigos_input = input("Introduce códigos promocionales separados por comas (o Enter para omitir): ").strip()
    
    total_final = totales["total"]
    envio_final = envio
    descuento = 0
    
    if codigos_input:
        codigos = [c.strip() for c in codigos_input.split(",")]
        total_final, envio_final, descuento = aplicar_promos(totales["total"], envio, *codigos)
    
    # Mostrar resumen
    print("\n" + "="*60)
    print("RESUMEN DEL PEDIDO")
    print("="*60)
    
    for codigo, cantidad in carrito.items():
        producto = catalogo[codigo]
        print(f"{producto['nombre']} x{cantidad} - {producto['precio'] * cantidad:.2f}€")
    
    print("-" * 60)
    print(f"Subtotal: {totales['subtotal']:.2f}€")
    print(f"IVA (21%): {totales['iva_aplicado']:.2f}€")
    print(f"Total productos: {totales['total']:.2f}€")
    print(f"Envío ({zona}): {envio_final:.2f}€")
    
    if descuento > 0:
        print(f"Descuento aplicado: -{descuento:.2f}€")
    
    total_con_envio = total_final + envio_final
    print(f"\n💰 TOTAL A PAGAR: {total_con_envio:.2f}€")
    print("="*60)
    
    # Confirmación
    confirmacion = input("\n¿Confirmar pedido? (S/N): ").strip().upper()
    
    if confirmacion == "S":
        # Descontar stock
        for codigo, cantidad in carrito.items():
            catalogo[codigo]["stock"] -= cantidad
            
            # Registrar productos vendidos
            if codigo in productos_vendidos:
                productos_vendidos[codigo] += cantidad
            else:
                productos_vendidos[codigo] = cantidad
        
        # Guardar pedido como confirmado
        pedido = {
            "carrito": carrito.copy(),
            "total": total_con_envio,
            "zona": zona
        }
        pedidos_confirmados.append(pedido)
        
        print("\n✅ ¡Pedido confirmado! Gracias por tu compra.")
        carrito.clear()
    else:
        # Guardar pedido como cancelado
        pedido = {
            "carrito": carrito.copy(),
            "total": total_con_envio,
            "zona": zona
        }
        pedidos_cancelados.append(pedido)
        
        print("\n❌ Pedido cancelado.")
        carrito.clear()


def mostrar_menu():
    """
    Muestra el menú principal del programa.
    """
    print("\n" + "="*60)
    print("MINI AMAZON - MENÚ PRINCIPAL")
    print("="*60)
    print("1. Ver catálogo")
    print("2. Añadir producto al carrito")
    print("3. Quitar producto del carrito")
    print("4. Ver carrito")
    print("5. Confirmar pedido")
    print("0. Salir")
    print("="*60)


def informe_final():
    """
    Muestra el informe final con estadísticas de pedidos.
    Usa for-else para detectar si no hubo ventas.
    """
    print("\n" + "="*60)
    print("INFORME FINAL")
    print("="*60)
    
    # Pedidos confirmados
    print(f"\n📦 Pedidos confirmados: {len(pedidos_confirmados)}")
    for i, pedido in enumerate(pedidos_confirmados, 1):
        print(f"  Pedido {i}: {pedido['total']:.2f}€ - Zona: {pedido['zona']}")
    
    # Pedidos cancelados
    print(f"\n❌ Pedidos cancelados: {len(pedidos_cancelados)}")
    for i, pedido in enumerate(pedidos_cancelados, 1):
        print(f"  Pedido {i}: {pedido['total']:.2f}€ - Zona: {pedido['zona']}")
    
    # Producto más vendido (usando for-else)
    print("\n🏆 Producto más vendido:")
    
    for codigo, cantidad in productos_vendidos.items():
        # Encontrar el producto con mayor cantidad
        max_codigo = max(productos_vendidos, key=productos_vendidos.get)
        max_cantidad = productos_vendidos[max_codigo]
        producto = CATALOGO[max_codigo]
        print(f"  {producto['nombre']} ({max_codigo}): {max_cantidad} unidades")
        break  # Solo mostrar el primero
    else:
        # Se ejecuta si el for no encuentra ningún producto vendido
        print("  No se realizaron ventas durante esta sesión.")
    
    print("="*60)


def main():
    """
    Función principal que ejecuta el programa.
    """
    carrito = {}
    print("¡Bienvenido a Mini Amazon!")
    
    # Bucle principal del menú (usando while)
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()
        
        if opcion == "1":
            # Ver catálogo
            mostrar_catalogo(CATALOGO)
        
        elif opcion == "2":
            # Añadir producto al carrito
            codigo = input("Introduce el código del producto: ").strip().upper()
            
            # Usar while-else para validar la cantidad
            intentos = 0
            while intentos < 3:
                try:
                    cantidad = int(input("Introduce la cantidad: "))
                    if cantidad > 0:
                        agregar_al_carrito(carrito, CATALOGO, codigo, cantidad)
                        break
                    else:
                        print("❌ La cantidad debe ser mayor que 0.")
                        intentos += 1
                except ValueError:
                    print("❌ Por favor, introduce un número válido.")
                    intentos += 1
            else:
                # Se ejecuta si el while termina sin break
                print("❌ Demasiados intentos fallidos. Volviendo al menú.")
        
        elif opcion == "3":
            # Quitar producto del carrito
            if not carrito:
                print("\n❌ El carrito está vacío.")
            else:
                mostrar_carrito(carrito, CATALOGO)
                codigo = input("\nIntroduce el código del producto a quitar: ").strip().upper()
                
                try:
                    cantidad = int(input("Introduce la cantidad a quitar: "))
                    if cantidad > 0:
                        quitar_del_carrito(carrito, codigo, cantidad)
                    else:
                        print("❌ La cantidad debe ser mayor que 0.")
                except ValueError:
                    print("❌ Por favor, introduce un número válido.")
        
        elif opcion == "4":
            # Ver carrito
            mostrar_carrito(carrito, CATALOGO)
            if carrito:
                totales = calcular_totales(carrito, CATALOGO)
                print(f"\nSubtotal: {totales['subtotal']:.2f}€")
                print(f"IVA (21%): {totales['iva_aplicado']:.2f}€")
                print(f"Total: {totales['total']:.2f}€")
                print(f"Peso total: {totales['peso_total']:.2f} kg")
        
        elif opcion == "5":
            # Confirmar pedido
            confirmar_pedido(carrito, CATALOGO)
        
        elif opcion == "0":
            # Salir
            print("\n¡Gracias por usar Mini Amazon!")
            break
        
        else:
            print("\n❌ Opción no válida. Por favor, selecciona una opción del menú.")
    
    # Mostrar informe final al salir
    informe_final()


# Punto de entrada del programa
if __name__ == "__main__":
    main()
