
class Empleado:
    """Esta clase solo maneja datos del empleado."""
    def __init__(self, nombre, puesto):
        self.nombre = nombre
        self.puesto = puesto

    def obtener_info(self):
        return f"Empleado: {self.nombre} | Puesto: {self.puesto}"

class GuardadorDeArchivos:
    """Esta clase solo se encarga de guardar información (Persistencia)."""
    def guardar_en_txt(self, informacion, nombre_archivo):
        try:
            with open(nombre_archivo, "w") as f:
                f.write(informacion)
            print(f"✅ Éxito: Se guardó el archivo '{nombre_archivo}' correctamente.")
        except Exception as e:
            print(f"❌ Error al guardar: {e}")

# --- DEMOSTRACIÓN ---
if __name__ == "__main__":
    print("--- DEMO PRINCIPIO SRP ---")
    
    # 1. Creamos el empleado
    emp = Empleado("David Lara", "Ingeniero de Software")
    
    # 2. Usamos el servicio externo para guardar (Desacoplado)
    guardador = GuardadorDeArchivos()
    guardador.guardar_en_txt(emp.obtener_info(), "empleado_srp.txt")