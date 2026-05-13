from entidad import EntidadSistema # pyright: ignore[reportMissingImports]
from abc import abstractmethod 
class Servicio(EntidadSistema):
    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        pass

class ReservaSala(Servicio):
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        base = 50 * duracion
        return base + (base * impuesto) - descuento

    def descripcion(self):
        return "Reserva de sala"

class AlquilerEquipo(Servicio):
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        base = 30 * duracion
        return base + (base * impuesto) - descuento

    def descripcion(self):
        return "Alquiler de equipo"

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        base = 100 * duracion
        return base + (base * impuesto) - descuento

    def descripcion(self):
        return "Asesoría especializada"
