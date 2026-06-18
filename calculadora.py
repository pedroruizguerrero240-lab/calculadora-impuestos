# Calculadora de impuestos básica
def calcular_impuestos(monto_base):
    iva_porcentaje = 0.15
    retencion_porcentaje = 0.10
    
    valor_iva = monto_base * iva_porcentaje
    valor_retencion = monto_base * retencion_porcentaje
    total_a_pagar = monto_base + valor_iva - valor_retencion
    
    return valor_iva, valor_retencion, total_a_pagar

# Ejemplo de uso
monto = float(input("Ingrese el valor del servicio: $"))
iva, retencion, total = calcular_impuestos(monto)

print(f"\n--- Resumen ---")
print(f"Subtotal: ${monto:.2f}")
print(f"IVA (15%): ${iva:.2f}")
print(f"Retención (10%): ${retencion:.2f}")
print(f"Total a recibir: ${total:.2f}")