# Principio Abierto/Cerrado (OCP)
from abc import ABC, abstractmethod

# Clase Abstracta (El contrato)
class EstrategiaDescuento(ABC):
    @abstractmethod
    def calcular(self, precio):
        pass

# Extension 1: Descuento Normal
class DescuentoRegular(EstrategiaDescuento):
    def calcular(self, precio):
        return precio  # No hay descuento

# Extension 2: Descuento VIP
class DescuentoVIP(EstrategiaDescuento):
    def calcular(self, precio):
        return precio * 0.80  # 20% off

# Extension 3: Descuento Black Friday (Nuevo requerimiento)
class DescuentoBlackFriday(EstrategiaDescuento):
    def calcular(self, precio):
        return precio * 0.50  # 50% off

class CalculadoraPrecios:
    def procesar_orden(self, precio, estrategia: EstrategiaDescuento):
        precio_final = estrategia.calcular(precio)
        print(f"Precio original: ${precio} | Precio final ({estrategia.__class__.__name__}): ${precio_final}")

# --- DEMOSTRACIÓN ---
if __name__ == "__main__":
    print("--- DEMO PRINCIPIO OCP ---")
    calc = CalculadoraPrecios()
    precio_base = 1000

    # Podemos cambiar el comportamiento cambiando la clase, sin editar la calculadora
    calc.procesar_orden(precio_base, DescuentoRegular())
    calc.procesar_orden(precio_base, DescuentoVIP())
    calc.procesar_orden(precio_base, DescuentoBlackFriday())