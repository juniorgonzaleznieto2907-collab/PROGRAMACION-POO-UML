class Usuario:
    def _init_(self, nombre, apellido, n_cuenta, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.n_cuenta = n_cuenta
        self.direccion = direccion
        self.login = login
        self.password = password
        
    def enviar_sugerencia(self, sugerencia):
        return "Sugerencia enviada: " + sugerencia
    
    def leer(self):
        return f"Nombre: {self.nombre}, Apellido: {self.apellido}, N° Cuenta: {self.n_cuenta}, Direccion: {self.direccion}, Login: {self.login}"
    
    def comprar(self):
        return "activo"
    
    def vender(self):
        return "activo"
    
    def realizar_reclamacion(self, reclamacion):
        return "Reclamacion enviada: " + reclamacion