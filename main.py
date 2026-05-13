from cliente import Cliente # pyright: ignore[reportMissingImports]
from servicio import ReservaSala, AlquilerEquipo, AsesoriaEspecializada # pyright: ignore[reportMissingImports]
from reserva import Reserva  # type: ignore

# Simulación de operaciones
def ejecutar_pruebas():
    # 1. Cliente válido
    cliente1 = Cliente("Ana", "ana@mail.com", "1234567")
    print(cliente1.descripcion())

    # 2. Cliente inválido (sin nombre)
    try:
        cliente2 = Cliente("", "correo@mail.com")
    except Exception as e:
        print(f"Error: {e}")

    # 3. Cliente inválido (correo sin @)
    try:
        cliente3 = Cliente("Pedro", "pedro.com")
    except Exception as e:
        print(f"Error: {e}")

    # 4. Servicio válido (ReservaSala)
    servicio1 = ReservaSala()
    print(servicio1.descripcion(), "Costo:", servicio1.calcular_costo(2, impuesto=0.19))

    # 5. Servicio válido (AlquilerEquipo)
    servicio2 = AlquilerEquipo()
    print(servicio2.descripcion(), "Costo:", servicio2.calcular_costo(3))

    # 6. Servicio válido (AsesoriaEspecializada)
    servicio3 = AsesoriaEspecializada()
    print(servicio3.descripcion(), "Costo:", servicio3.calcular_costo(1, descuento=20))

    # 7. Reserva válida y confirmación
    reserva1 = Reserva(cliente1, servicio1, 2)
    print(reserva1.confirmar())

    # 8. Reserva inválida (duración negativa)
    try:
        reserva2 = Reserva(cliente1, servicio2, -1)
    except Exception as e:
        print(f"Error: {e}")

    # 9. Cancelar una reserva
    print(reserva1.cancelar())

    # 10. Calcular costo con impuestos y descuentos
    print("Costo asesoría con IVA y descuento:",
          servicio3.calcular_costo(2, impuesto=0.19, descuento=50))

if __name__ == "__main__":
    ejecutar_pruebas()
