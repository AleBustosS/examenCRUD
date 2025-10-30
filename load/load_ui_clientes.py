from PyQt5 import QtWidgets, QtCore, uic
from PyQt5.QtCore import QPropertyAnimation
from modelo.clientedao import ClienteDAO

class Load_ui_clientes(QtWidgets.QMainWindow):
    def __init__(self, main_window):
        super().__init__()
        uic.loadUi("ui/clientes.ui", self)
        self.show()

        self.main_window = main_window
        self.clientedao = ClienteDAO()

        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)

       
        self.boton_salir_cliente.clicked.connect(self.regresar_menu)

 
        self.tabla_cliente.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)


        self.boton_crear_cliente.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_agregar))
        self.boton_buscar_cliente.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_buscar))
        self.boton_editar_cliente.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_actualizar))
        self.boton_eliminar_cliente.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_eliminar))
        self.boton_listar_cliente.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_consultar))
        self.boton_buscar_eliminar_cliente.clicked.connect(self.buscar_eliminar_cliente)


        self.boton_accion_crear_cliente.clicked.connect(self.guardar_cliente)
        self.boton_accion_actualizar_cliente.clicked.connect(self.actualizar_cliente)
        self.boton_accion_eliminar_cliente.clicked.connect(self.eliminar_cliente)
        self.boton_accion_limpiar_cliente.clicked.connect(self.limpiar_formulario)
        self.boton_accion_refrescar_cliente.clicked.connect(self.llenar_tabla)

        self.boton_buscar_buscar_cliente.clicked.connect(self.buscar_buscar_cliente)
        self.boton_buscar_actualizar_cliente.clicked.connect(self.buscar_actualizar_cliente)
        self.boton_buscar_eliminar_cliente.clicked.connect(self.buscar_eliminar_cliente)

        self.frame_superior.mouseMoveEvent = self.mover_ventana
        self.boton_menu_cliente.clicked.connect(self.mover_menu)

    def regresar_menu(self):
        self.close()
        self.main_window.show()
        page_menu = self.main_window.findChild(QtWidgets.QWidget, "page_2")
        self.main_window.stackedWidget.setCurrentWidget(page_menu)

    def limpiar_formulario(self):
        for campo in [
            self.nombre_crear_2, self.direccion_crear, self.tel_crear,
            self.nombre_actualizar, self.direccion_actualizar, self.tel_actualizar,
            self.nombre_eliminar, self.direccion_eliminar, self.tel_eliminar,
            self.nombre_buscar, self.direccion_buscar, self.tel_buscar
        ]:
            campo.clear()
        self.mensaje.clear()

    def llenar_tabla(self):
        datos = self.clientedao.listarClientes()
        self.tabla_cliente.setRowCount(len(datos))
        for fila, item in enumerate(datos):
            self.tabla_cliente.setItem(fila, 0, QtWidgets.QTableWidgetItem(item[1]))
            self.tabla_cliente.setItem(fila, 1, QtWidgets.QTableWidgetItem(item[2]))
            self.tabla_cliente.setItem(fila, 2, QtWidgets.QTableWidgetItem(item[3]))

    def guardar_cliente(self):
        self.clientedao.cliente.nombre = self.nombre_crear_2.text()
        self.clientedao.cliente.direccion = self.direccion_crear.text()
        self.clientedao.cliente.telefono = self.tel_crear.text()

        if self.clientedao.guardarCliente():
            self.mensaje.setText("Cliente registrado correctamente")
            self.limpiar_formulario()
            self.llenar_tabla()
        else:
            self.mensaje.setText("Error al registrar el cliente")

    def buscar_buscar_cliente(self):
        self.clientedao.cliente.nombre = self.nombre_buscar.text()
        datos = self.clientedao.buscarClientePorNombre()
        if datos:
            self.direccion_buscar.setText(datos[0][2])
            self.tel_buscar.setText(datos[0][3])
        else:
            self.mensaje.setText("Cliente no existe!")

    def buscar_actualizar_cliente(self):
        self.clientedao.cliente.nombre = self.nombre_actualizar.text()
        datos = self.clientedao.buscarClientePorNombre()
        if datos:
            self.direccion_actualizar.setText(datos[0][2])
            self.tel_actualizar.setText(datos[0][3])
        else:
            self.mensaje.setText("Cliente no existe!")

    def buscar_eliminar_cliente(self):
        self.clientedao.cliente.nombre = self.nombre_eliminar.text()
        datos = self.clientedao.buscarClientePorNombre()
        if datos:
            self.direccion_eliminar.setText(datos[0][2])
            self.tel_eliminar.setText(datos[0][3])
        else:
            self.mensaje.setText("Cliente no existe!")

    def actualizar_cliente(self):
        self.clientedao.cliente.nombre = self.nombre_actualizar.text()
        self.clientedao.cliente.direccion = self.direccion_actualizar.text()
        self.clientedao.cliente.telefono = self.tel_actualizar.text()

        if self.clientedao.actualizarClientePorNombre():
            self.mensaje.setText("Cliente actualizado correctamente")
            self.limpiar_formulario()
            self.llenar_tabla()
        else:
            self.mensaje.setText("Error al actualizar el cliente")
    def eliminar_cliente(self):
        self.clientedao.cliente.nombre = self.nombre_eliminar.text()

        if self.clientedao.eliminarClientePorNombre():
            self.mensaje.setText("Cliente eliminado correctamente")
            self.limpiar_formulario()
            self.llenar_tabla()
        else:
            self.mensaje.setText("Error al eliminar el cliente")

    def mousePressEvent(self, event):
            self.clickPosition = event.globalPos()

    def mover_ventana(self, event):
            if not self.isMaximized() and event.buttons() == QtCore.Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.clickPosition)
                self.clickPosition = event.globalPos()
                event.accept()

    def mover_menu(self):
        width = self.frame_lateral.width()
        extender = 200 if width == 0 else 0
        self.boton_menu_cliente.setText("Menú" if width == 0 else "")
        self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
        self.animacion.setStartValue(width)
        self.animacion.setEndValue(extender)
        self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
        self.animacion.setDuration(300)
        self.animacion.start()

        self.animacionb = QPropertyAnimation(self.boton_menu_cliente, b'minimumWidth')
        self.animacionb.setStartValue(width)
        self.animacionb.setEndValue(extender)
        self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
        self.animacionb.setDuration(300)
        self.animacionb.start()