

class Usuario:
    def __init__(self, nombre, id_empleado, rol):
        self.nombre = nombre
        self.id_empleado = id_empleado
        self.rol = rol

    def controlar_maquina(self, maquina):
        print(f"{self.nombre} ({self.rol}) está controlando la máquina {maquina.nombre} desde una tablet.")

    def mostrar_info(self):
        print(f"Empleado: {self.nombre} | ID: {self.id_empleado} | Rol: {self.rol}")



class Maquina:
    def __init__(self, nombre, tipo, estado):
        self.nombre = nombre
        self.tipo = tipo
        self.estado = estado

    def ensamblar_carro(self, carro):
        print(f"La máquina {self.nombre} está ensamblando el carro {carro.modelo}.")
        carro.estado = "Ensamblado"
        print(f"El carro ahora tiene estado: {carro.estado}")

    def mostrar_info(self):
        print(f"Máquina: {self.nombre} | Tipo: {self.tipo} | Estado: {self.estado}")



class Carro:
    def __init__(self, modelo, color, año):
        self.modelo = modelo
        self.color = color
        self.año = año
        self.estado = "Sin ensamblar"

    def mostrar_info(self):
        print(f"Carro modelo: {self.modelo} | Color: {self.color} | Año: {self.año} | Estado: {self.estado}")



if __name__ == "__main__":
   
    usuario1 = Usuario("Carlos", "U001", "Operador de ensamblaje")
    maquina1 = Maquina("Robot-Brazo-A1", "Automatizada", "Activa")
    carro1 = Carro("Sedán 2025", "Azul", 2025)

    
    print("=== ESTADO INICIAL ===")
    usuario1.mostrar_info()
    maquina1.mostrar_info()
    carro1.mostrar_info()
    print()

   
    print("=== PROCESO DE ENSAMBLAJE ===")
    usuario1.controlar_maquina(maquina1)
    maquina1.ensamblar_carro(carro1)
    print()

    
    print("=== ESTADO FINAL DEL CARRO ===")
    carro1.mostrar_info()
