from  modelos_visitante import Visitante 


class VisitaServicio:
    def __init__(self):
        self._visitantes = []

    def registrar_visitante(self, cedula, nombre, motivo):
        # Validación de duplicados
        for visitante in self._visitantes:
            if visitante.cedula == cedula:
                raise ValueError("La cédula ya está registrada.")

        nuevo = Visitante(cedula, nombre, motivo)
        self._visitantes.append(nuevo)

    def obtener_visitantes(self):
        return self._visitantes.copy()

    def eliminar_visitante(self, cedula):
        for visitante in self._visitantes:
            if visitante.cedula == cedula:
                self._visitantes.remove(visitante)
                return
        raise ValueError("Visitante no encontrado.") 