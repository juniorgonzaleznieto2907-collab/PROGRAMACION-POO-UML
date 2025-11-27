from modelo_Usuario import Usuario 
from modelo_Servidor import Servidor 
from modelo_Indexador import Indexador 
from modelo_Procesador import Procesador 
from modelo_Recolector import Recolector 
from modelo_Hilo import Hilo 
from modelo_Editorial import Editorial 
from modelo_Producto import Producto 
from modelo_Libro import Libro 
from modelo_Revista import Revista 
from modelo_ArticuloDeSegundaMano import ArticuloDeSegundaMano 
from modelo_Novedades import Novedades 
from modelo_Articulo_Online import Articulo_Online 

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
