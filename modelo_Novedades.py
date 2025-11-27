class Novedades:
    def _init_(self, clasificacion, tema):
        self.clasificacion = clasificacion
        self.tema = tema
        
    def cambiar_clasificacion(self):
        return "Clasificacion cambiada"