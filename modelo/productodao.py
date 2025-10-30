from modelo.conexionbd import ConexionBD
from modelo.producto import Producto

class ProductoDAO:

    def __init__(self):
        self.bd = ConexionBD()
        self.producto = Producto()

    # ===================================================================================================
    # MÉTODOS DE CONSULTA
    # ===================================================================================================

    def listarProductos(self):
        filas = []
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            sp = "EXEC [dbo].[sp_listar_productos]"
            cursor.execute(sp)
            filas = cursor.fetchall()
        except Exception as e:
            print(f"Error al listar los productos: {e}")
        finally:
            self.bd.cerrarConexionBD()
            return filas

    def buscarProductos(self):
        filas = []
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            sp = "EXEC [dbo].[sp_buscar_productos] @clave=?"
            param = [self.producto.clave]
            cursor.execute(sp, param)
            filas = cursor.fetchall()
        except Exception as e:
            print(f"Error al buscar los productos: {e}")
        finally:
            self.bd.cerrarConexionBD()
            return filas

    def contarProductos(self):
        cantidad = 0
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            query = "SELECT [dbo].fn_contar_productos"
            cursor.execute(query)
            resultado_fetch = cursor.fetchone()
            if resultado_fetch:
                cantidad = resultado_fetch[0]
        except Exception as e:
            print(f"Error al contar los productos: {e}")
        finally:
            self.bd.cerrarConexionBD()
            return cantidad

    # ===================================================================================================
    # MÉTODOS DE MODIFICACIÓN
    # ===================================================================================================

    def guardarProducto(self):
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            sp = "EXEC [dbo].[sp_insertar_producto] @clave=?, @descripcion=?, @existencia=?, @precio=?"
            params = (
                self.producto.clave,
                self.producto.descripcion,
                self.producto.existencia,
                self.producto.precio
            )
            cursor.execute(sp, params)
            self.bd.conexion.commit()
            return True
        except Exception as e:
            print(f"Error al guardar el producto: {e}")
            if self.bd.conexion:
                self.bd.conexion.rollback()
            return False
        finally:
            self.bd.cerrarConexionBD()

    def actualizarProducto(self):
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            sp = "EXEC [dbo].[sp_actualizar_producto] @id_producto=?, @clave=?, @descripcion=?, @existencia=?, @precio=?"
            params = (
                self.producto.id_producto,
                self.producto.clave,
                self.producto.descripcion,
                self.producto.existencia,
                self.producto.precio
            )
            cursor.execute(sp, params)
            self.bd.conexion.commit()
            return True
        except Exception as e:
            print(f"Error al actualizar el producto: {e}")
            if self.bd.conexion:
                self.bd.conexion.rollback()
            return False
        finally:
            self.bd.cerrarConexionBD()

    def eliminarProducto(self):
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            sp = "EXEC [dbo].[sp_eliminar_producto] @id_producto=?"
            params = (self.producto.id_producto,)
            cursor.execute(sp, params)
            self.bd.conexion.commit()
            return True
        except Exception as e:
            print(f"Error al eliminar el producto: {e}")
            if self.bd.conexion:
                self.bd.conexion.rollback()
            return False
        finally:
            self.bd.cerrarConexionBD()