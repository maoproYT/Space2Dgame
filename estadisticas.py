class Estadisticas():
    def __init__(self,configuraciones):
        self.configuraciones = configuraciones
        self.reset_stats()

    def reset_stats(self):
        self.naves_restantes = self.configuraciones.cantidad_naves