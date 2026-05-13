import logging

logging.basicConfig(filename="logs.txt", level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

class Reserva:
    def __init__(self, cliente, servicio, duracion):
        try:
            if duracion <= 0:
                raise ValueError("Duración inválida")
            self.cliente = cliente
            self.servicio = servicio
            self.duracion = duracion
            self.estado = "Pendiente"
            logging.info(f"Reserva creada: {cliente.get_nombre()} - {servicio.descripcion()}")
        except Exception as e:
            logging.error(f"Error creando reserva: {e}")
            raise

    def confirmar(self):
        try:
            self.estado = "Confirmada"
            logging.info(f"Reserva confirmada para {self.cliente.get_nombre()}")
            return f"Reserva confirmada para {self.cliente.get_nombre()}"
        except Exception as e:
            logging.error(f"Error confirmando reserva: {e}")

    def cancelar(self):
        try:
            self.estado = "Cancelada"
            logging.info(f"Reserva cancelada para {self.cliente.get_nombre()}")
            return f"Reserva cancelada para {self.cliente.get_nombre()}"
        except Exception as e:
            logging.error(f"Error cancelando reserva: {e}")
