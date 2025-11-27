class Servidor:
    def _init_(self):
        self.usuario = " "
        self.password = " "
        self.estado = " "

    def enviar_sugerencia(self, sugerencia):
        return "Sugerencia recibida: " + sugerencia

    def leer(self):
        return f"Servidor - Usuario: {self.usuario}, Estado: {self.estado}, Password: {self.password}"