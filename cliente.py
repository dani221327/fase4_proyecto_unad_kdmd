from entidad import EntidadSistema

class Cliente(EntidadSistema):
    def __init__(self, nombre, correo, telefono=""):
        if not nombre or not correo:
            raise ValueError("Nombre y correo son obligatorios")
        if "@" not in correo:
            raise ValueError("Correo inválido")
        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

    def descripcion(self):
        return f"Cliente: {self.__nombre}, Correo: {self.__correo}, Tel: {self.__telefono}"

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    def get_telefono(self):
        return self.__telefono
