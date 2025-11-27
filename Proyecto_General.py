#****************zona de clases******************* 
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
    
class Servidor:
    def _init_(self):
        self.usuario = " "
        self.password = " "
        self.estado = " "

    def enviar_sugerencia(self, sugerencia):
        return "Sugerencia recibida: " + sugerencia

    def leer(self):
        return f"Servidor - Usuario: {self.usuario}, Estado: {self.estado}, Password: {self.password}"

class Indexador:
    def actualiza_almacen(self):
        return "Almacen actualizado"
    
    def envia_resultado_busqueda(self):
        return "Resultado de busqueda enviado"
    
class Procesador:
    def mandar_datos_de_venta(self):
        return "Datos de venta enviados"
    
    def mandar_articulo_online(self):
        return "Articulo online enviado"
    
    def envia_sugerencia_administrador(self):
        return "Sugerencia enviada al administrador"
    
    def modificar_stock(self):
        return "Stock modificado"
    
    def realizar_cobro(self):
        return "Cobro realizado"
    
    def realizar_pago(self):
        return "Pago realizado"
    
    def actualiza_catalogo(self):
        return "Catalogo actualizado"
    
    def realiza_busqueda(self):
        return "Busqueda realizada"
    
class Recolector:
    def envia_novedades(self):
        return "Novedades enviadas"
    
class Hilo:
    def busca_novedades(self):
        return "Buscando novedades"
    
class Editorial:
    def _init_(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        
    def vender(self):
        return "Libro vendido"
    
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
        
class Libro:
    def _init_(self, genero):
        self.genero = genero

class Revista:
    def _init_(self, categoria):
        self.categoria = categoria
        
class ArticuloDeSegundaMano:
    def _init_(self, clasificacion, tema, vendedor):
        self.clasificacion = clasificacion
        self.tema = tema
        self.vendedor = vendedor

class Novedades:
    def _init_(self, clasificacion, tema):
        self.clasificacion = clasificacion
        self.tema = tema
        
    def cambiar_clasificacion(self):
        return "Clasificacion cambiada"
    
class Articulo_online:
    def _init_(self, tema):
        self.tema = tema
    
    def publicar(self):
        return "Articulo publicado"
    
    
#*************zona de codigo  principal*******************
obj_usuario = Usuario("Juan", "Perez", "123456", "Calle Falsa 123", "juanp", "password123")
dato_s = obj_usuario.enviar_sugerencia("activo")
dato_l = obj_usuario.leer()
dato_v = obj_usuario.vender()
dato_r = obj_usuario.realizar_reclamacion("reclamado")
print(dato_s)
print(dato_l)
print(dato_v)
print(dato_r)

obj_usuario.comprar()
obj_usuario.vender()
print(obj_usuario.realizar_reclamacion("Producto defectuoso"))

dato_sugerencia = obj_usuario.enviar_sugerencia("activo")

obj_usuario.servidor = Servidor()
print(obj_usuario.servidor.enviar_sugerencia(dato_sugerencia))

obj_usuario.servidor = Servidor()
print(obj_usuario.servidor.leer())

obj_procesador = Procesador()
print(obj_procesador.mandar_datos_de_venta())
print(obj_procesador.mandar_articulo_online())
print(obj_procesador.envia_sugerencia_administrador())
print(obj_procesador.modificar_stock())

obj_procesador = Usuario("Ana", "Gomez", "654321", "Avenida Siempre Viva 456", "anag", "password456")
print(obj_procesador.leer())
print(obj_procesador.realizar_cobro())

obj_producto = Producto(19.99, "El Gran Libro", "Carlos Ruiz", "Editorial XYZ", 2020, "Ficcion")
print(obj_producto.vender())
print(obj_producto.comprar())
print(obj_producto.vender_catalpogo())


obj_libro = Libro("Ficcion")
obj_revista = Revista("Moda")
obj_articulo = ArticuloDeSegundaMano("Electronica", "Telefonos", "Pedro")
obj_novedades = Novedades("Tecnologia", "Gadgets")
print(obj_novedades.cambiar_clasificacion())
obj_articulo_online = Articulo_online("Tecnologia")
print(obj_articulo_online.publicar())