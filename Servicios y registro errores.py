from abc import ABC, abstractmethod
from datetime import datetime

# =========================
# ARCHIVO DE LOGS
# =========================

def registrar_log(mensaje):
    with open("logs.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{datetime.now()} - {mensaje}\n")

# =========================
# EXCEPCIONES PERSONALIZADAS
# =========================

class ClienteError(Exception):
    pass

class ServicioError(Exception):
    pass

class ReservaError(Exception):
    pass

# =========================
# CLASE ABSTRACTA PERSONA
# =========================

class Persona(ABC):

    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    @abstractmethod
    def mostrar_datos(self):
        pass

# =========================
# CLASE CLIENTE
# =========================

class Cliente(Persona):

    def __init__(self, nombre, documento, correo):
        super().__init__(nombre, documento)

        if not nombre.strip():
            raise ClienteError("El nombre no puede estar vacío")

        if len(documento) < 5:
            raise ClienteError("Documento inválido")

        if "@" not in correo:
            raise ClienteError("Correo inválido")

        self.__correo = correo

    def mostrar_datos(self):
        return f"Cliente: {self.nombre} - Documento: {self.documento}"

    def obtener_correo(self):
        return self.__correo

# =========================
# CLASE ABSTRACTA SERVICIO
# =========================

class Servicio(ABC):

    def __init__(self, nombre, tarifa):
        self.nombre = nombre
        self.tarifa = tarifa

    @abstractmethod
    def calcular_costo(self, horas):
        pass

    @abstractmethod
    def descripcion(self):
        pass

# =========================
# SERVICIO RESERVA SALA
# =========================

class ReservaSala(Servicio):

    def calcular_costo(self, horas, descuento=0):
        total = self.tarifa * horas
        return total - descuento

    def descripcion(self):
        return "Servicio de reserva de sala"

# =========================
# SERVICIO ALQUILER EQUIPOS
# =========================

class AlquilerEquipos(Servicio):

    def calcular_costo(self, horas, impuesto=0):
        total = self.tarifa * horas
        return total + impuesto

    def descripcion(self):
        return "Servicio de alquiler de equipos"

# =========================
# SERVICIO ASESORIA
# =========================

class AsesoriaEspecializada(Servicio):

    def calcular_costo(self, horas):
        return self.tarifa * horas

    def descripcion(self):
        return "Servicio de asesoría especializada"

# =========================
# CLASE RESERVA
# =========================

class Reserva:

    def __init__(self, cliente, servicio, horas):

        if horas <= 0:
            raise ReservaError("La duración debe ser mayor a cero")

        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas
        self.estado = "Pendiente"

    def confirmar(self):
        self.estado = "Confirmada"
        registrar_log("Reserva confirmada")

    def cancelar(self):
        self.estado = "Cancelada"
        registrar_log("Reserva cancelada")

    def procesar(self):

        try:
            costo = self.servicio.calcular_costo(self.horas)
            self.confirmar()

        except Exception as e:
            registrar_log(f"Error procesando reserva: {e}")
            raise ReservaError("No fue posible procesar la reserva") from e

        else:
            return costo

        finally:
            registrar_log("Proceso de reserva finalizado")

# =========================
# LISTAS DEL SISTEMA
# =========================

clientes = []
reservas = []

# =========================
# OPERACIONES DEL SISTEMA
# =========================

print("=== SISTEMA SOFTWARE FJ ===")

# OPERACION 1
try:
    cliente1 = Cliente("Juliet Gomez", "12345", "juliet@gmail.com")
    clientes.append(cliente1)
    print("Cliente registrado correctamente")
except ClienteError as e:
    print(e)
    registrar_log(e)

# OPERACION 2
try:
    cliente2 = Cliente("", "111", "correo")
    clientes.append(cliente2)
except ClienteError as e:
    print("Error:", e)
    registrar_log(e)

# OPERACION 3
try:
    servicio1 = ReservaSala("Sala VIP", 50000)
    print(servicio1.descripcion())
except ServicioError as e:
    print(e)

# OPERACION 4
try:
    servicio2 = AlquilerEquipos("Computadores", 30000)
    print(servicio2.descripcion())
except ServicioError as e:
    print(e)

# OPERACION 5
try:
    servicio3 = AsesoriaEspecializada("Asesoría TI", 80000)
    print(servicio3.descripcion())
except ServicioError as e:
    print(e)

# OPERACION 6
try:
    reserva1 = Reserva(cliente1, servicio1, 3)
    reservas.append(reserva1)
    print("Reserva creada")
except ReservaError as e:
    print(e)

# OPERACION 7
try:
    total = reserva1.procesar()
    print("Costo total:", total)
except ReservaError as e:
    print(e)

# OPERACION 8
try:
    reserva2 = Reserva(cliente1, servicio2, -2)
except ReservaError as e:
    print("Error:", e)
    registrar_log(e)

# OPERACION 9
try:
    reserva3 = Reserva(cliente1, servicio3, 2)
    reservas.append(reserva3)
    print("Reserva de asesoría creada")
except ReservaError as e:
    print(e)

# OPERACION 10
try:
    total2 = reserva3.procesar()
    print("Costo total asesoría:", total2)
except ReservaError as e:
    print(e)

print("Sistema ejecutado correctamente")
