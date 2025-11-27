class Producto:
    def _init_(self, precio, titulo, autor, editorial, ano_de_edicion, preferencias):
        self.precio = precio
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.ano_de_edicion = ano_de_edicion
        self.preferencias = preferencias
        
    def vender(self):
        return "Producto vendido"
        
    def comprar(self):
        return "Producto comprado"
    
    def vender_catalpogo(self):
        return "Catalogo vendido"