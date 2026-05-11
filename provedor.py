
print("=== REPORTE DE INVENTARIO ===\n")


n = int(input("¿Cuántos productos deseas registrar? "))

for i in range(1, n+1):
    stock = int(input(f"Ingrese el stock del Producto {i}: "))
    
    if stock < 10:
        print(f"Producto {i}: {stock} unidades → ALERTA: Reponer stock")
    else:
        print(f"Producto {i}: {stock} unidades → Stock suficiente")

print("\n=== FIN DEL REPORTE ===")