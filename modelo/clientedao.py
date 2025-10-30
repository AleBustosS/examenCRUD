from modelo.conexionbd import ConexionBD
from modelo.cliente import Cliente

class ClienteDAO:
    def __init__(self):
        self.bd = ConexionBD()
        self.cliente = Cliente()

    def listarClientes(self):
        filas = []
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            sp = "EXEC [dbo].[sp_clientes_listar]"
            cursor.execute(sp)
            filas = cursor.fetchall()
        except Exception as e:
            print(f"Error al listar clientes: {e}")
        finally:
            self.bd.cerrarConexionBD()
            return filas

    def buscarClientePorNombre(self):
        filas = []
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            query = "SELECT id_cliente, nombre, direccion, telefono FROM clientes WHERE nombre = ?"
            param = [self.cliente.nombre]
            cursor.execute(query, param)
            filas = cursor.fetchall()
        except Exception as e:
            print(f"Error al buscar cliente: {e}")
        finally:
            self.bd.cerrarConexionBD()
            return filas

    def guardarCliente(self):
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            sp = "EXEC [dbo].[sp_clientes_agregar] @nombre=?, @direccion=?, @telefono=?"
            params = (self.cliente.nombre, self.cliente.direccion, self.cliente.telefono)
            cursor.execute(sp, params)
            self.bd.conexion.commit()
            return True
        except Exception as e:
            print(f"Error al guardar cliente: {e}")
            if self.bd.conexion:
                self.bd.conexion.rollback()
            return False
        finally:
            self.bd.cerrarConexionBD()

    def actualizarClientePorNombre(self):
        """
        Actualiza un cliente buscando primero su ID por nombre
        y luego llamando al procedimiento almacenado sp_clientes_actualizar.
        """
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()

            # Buscar el ID del cliente por nombre
            query = "SELECT id_cliente FROM clientes WHERE nombre = ?"
            cursor.execute(query, (self.cliente.nombre,))
            fila = cursor.fetchone()

            if not fila:
                print("No se encontró un cliente con ese nombre.")
                return False

            id_cliente = fila[0]

            # Llamar al procedimiento almacenado
            sp = "EXEC [dbo].[sp_clientes_actualizar] @id_cliente=?, @nombre=?, @direccion=?, @telefono=?"
            params = (id_cliente, self.cliente.nombre, self.cliente.direccion, self.cliente.telefono)
            cursor.execute(sp, params)
            self.bd.conexion.commit()

            return True

        except Exception as e:
            print(f"Error al actualizar cliente: {e}")
            if self.bd.conexion:
                self.bd.conexion.rollback()
            return False

        finally:
            self.bd.cerrarConexionBD()


    def eliminarClientePorNombre(self):
        try:
            self.bd.establecerConexionBD()
            cursor = self.bd.conexion.cursor()
            query = "DELETE FROM clientes WHERE nombre=?"
            params = (self.cliente.nombre)
            cursor.execute(query, params)
            self.bd.conexion.commit()
            return True
        except Exception as e:
            print(f"Error al eliminar cliente: {e}")
            if self.bd.conexion:
                self.bd.conexion.rollback()
            return False
        finally:
            self.bd.cerrarConexionBD()