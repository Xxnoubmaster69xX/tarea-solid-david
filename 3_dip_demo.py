# Principio de Inversión de Dependencias (DIP)
from abc import ABC, abstractmethod

# Abstracción (Interfaz)
class BaseDeDatos(ABC):
    @abstractmethod
    def conectar(self): pass
    
    @abstractmethod
    def guardar(self, datos): pass

# Implementación de Bajo Nivel 1
class MySQLDatabase(BaseDeDatos):
    def conectar(self): print("Conectando a MySQL Server...")
    def guardar(self, datos): print(f"INSERT INTO mysql_table VALUES ({datos})")

# Implementación de Bajo Nivel 2
class MongoDatabase(BaseDeDatos):
    def conectar(self): print("Conectando a MongoDB Cluster...")
    def guardar(self, datos): print(f"db.collection.insertOne({{ data: '{datos}' }})")

# Alto Nivel (La App)
class AplicacionUsuario:
    # Inyección de Dependencia: No creamos la DB aquí, la recibimos
    def __init__(self, db: BaseDeDatos):
        self.db = db

    def registrar_usuario(self, usuario):
        self.db.conectar()
        self.db.guardar(usuario)
        print("Usuario registrado exitosamente.\n")

# --- DEMOSTRACIÓN ---
if __name__ == "__main__":
    print("--- DEMO PRINCIPIO DIP ---")

    # Caso 1: Usando MySQL
    print(">>> Usando MySQL:")
    app_sql = AplicacionUsuario(MySQLDatabase())
    app_sql.registrar_usuario("David")

    # Caso 2: Cambiamos a Mongo sin tocar la clase 'AplicacionUsuario'
    print(">>> Cambiando a Mongo:")
    app_mongo = AplicacionUsuario(MongoDatabase())
    app_mongo.registrar_usuario("David")