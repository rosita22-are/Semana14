class Visitante:
    def __init__(self, cedula: str, nombre: str, motivo: str):
        self._cedula = cedula
        self._nombre = nombre
        self._motivo = motivo

    # Getters (encapsulamiento)
    @property
    def cedula(self):
        return self._cedula

    @property
    def nombre(self):
        return self._nombre

    @property
    def motivo(self):
        return self._motivo 