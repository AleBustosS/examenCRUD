from PyQt5 import QtWidgets, QtCore, uic
from PyQt5.QtCore import QPropertyAnimation
from modelo.productodao import ProductoDAO

class Load_ui_productos(QtWidgets.QMainWindow):
    def __init__(self, main_window):
        super().__init__()
        uic.loadUi("ui/ui_productos.ui", self)
        self.show()

        self.main_window = main_window
        self.productodao = ProductoDAO()

        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)

        self.boton_salir.clicked.connect(self.regresar_menu)

        self.tabla_productos.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)

        self.boton_agregar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_agregar))
        self.boton_buscar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_buscar))
        self.boton_actualizar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_actualizar))
        self.boton_eliminar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_eliminar))
        self.boton_consultar.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_consultar))

        
        self.boton_accion_agregar.clicked.connect(self.guardar_producto)
        self.boton_accion_actualizar.clicked.connect(self.actualizar_producto)
        self.boton_accion_eliminar.clicked.connect(self.eliminar_producto)
        self.boton_accion_limpiar.clicked.connect(self.limpiar_formulario)
        self.boton_accion_refrescar.clicked.connect(self.llenar_tabla)

        self.boton_buscar_actualizar.clicked.connect(self.buscar_actualizar_producto)
        self.boton_buscar_eliminar.clicked.connect(self.buscar_producto)
        self.boton_buscar_buscar.clicked.connect(self.buscar_buscar_producto)

        self.frame_superior.mouseMoveEvent = self.mover_ventana
        self.boton_menu.clicked.connect(self.mover_menu)

    def regresar_menu(self):
        self.close()
        self.main_window.show()
        page_menu = self.main_window.findChild(QtWidgets.QWidget, "page_2")
        self.main_window.stackedWidget.setCurrentWidget(page_menu)

    def limpiar_formulario(self):
        for campo in [self.sku_agregar, self.descripcion_agregar, self.existencia_agregar, self.precio_agregar,
                      self.sku_actualizar, self.descripcion_actualizar, self.existencia_actualizar, self.precio_actualizar,
                      self.sku_eliminar, self.descripcion_eliminar, self.existencia_eliminar, self.precio_eliminar,
                      self.sku_buscar, self.descripcion_buscar, self.existencia_buscar, self.precio_buscar]:
            campo.clear()
        self.mensaje.clear()

    def llenar_tabla(self):
        datos = self.productodao.listarProductos()
        self.tabla_productos.setRowCount(len(datos))
        for fila, item in enumerate(datos):
            self.tabla_productos.setItem(fila, 0, QtWidgets.QTableWidgetItem(item[1]))
            self.tabla_productos.setItem(fila, 1, QtWidgets.QTableWidgetItem(item[2]))
            self.tabla_productos.setItem(fila, 2, QtWidgets.QTableWidgetItem(str(item[3])))
            self.tabla_productos.setItem(fila, 3, QtWidgets.QTableWidgetItem(str(item[4])))

    def guardar_producto(self):
        self.productodao.producto.clave = self.sku_agregar.text()
        self.productodao.producto.descripcion = self.descripcion_agregar.text()
        self.productodao.producto.existencia = int(self.existencia_agregar.text())
        self.productodao.producto.precio = float(self.precio_agregar.text())

        if self.productodao.guardarProducto():
            self.mensaje.setText("Producto registrado correctamente")
            self.limpiar_formulario()
            self.llenar_tabla()
        else:
            self.mensaje.setText("Error al registrar el producto")

    def buscar_actualizar_producto(self):
        self.productodao.producto.clave = self.sku_actualizar.text()
        datos = self.productodao.buscarProductos()
        if datos:
            self.productodao.producto.id_producto = datos[0][0]
            self.descripcion_actualizar.setText(datos[0][2])
            self.existencia_actualizar.setText(str(datos[0][3]))
            self.precio_actualizar.setText(str(datos[0][4]))
        else:
            self.mensaje.setText("SKU no existe!")

    def buscar_buscar_producto(self):
        self.productodao.producto.clave = self.sku_buscar.text()
        datos = self.productodao.buscarProductos()
        if datos:
            self.descripcion_buscar.setText(datos[0][2])
            self.existencia_buscar.setText(str(datos[0][3]))
            self.precio_buscar.setText(str(datos[0][4]))
        else:
            self.mensaje.setText("SKU no existe!")

    def buscar_producto(self):
        self.productodao.producto.clave = self.sku_eliminar.text()
        datos = self.productodao.buscarProductos()
        if datos:
            self.productodao.producto.id_producto = datos[0][0]
            self.descripcion_eliminar.setText(datos[0][2])
            self.existencia_eliminar.setText(str(datos[0][3]))
            self.precio_eliminar.setText(str(datos[0][4]))
        else:
            self.mensaje.setText("SKU no existe!")

    def actualizar_producto(self):
        self.productodao.producto.clave = self.sku_actualizar.text()
        self.productodao.producto.descripcion = self.descripcion_actualizar.text()
        self.productodao.producto.existencia = int(self.existencia_actualizar.text())
        self.productodao.producto.precio = float(self.precio_actualizar.text())

        if self.productodao.actualizarProducto():
            self.mensaje.setText("Producto actualizado correctamente")
            self.limpiar_formulario()
            self.llenar_tabla()
        else:
            self.mensaje.setText("Error al actualizar el producto")

    def eliminar_producto(self):
        if self.productodao.eliminarProducto():
            self.mensaje.setText("Producto eliminado correctamente")
            self.limpiar_formulario()
            self.llenar_tabla()
        else:
            self.mensaje.setText("Error al eliminar el producto")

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
        self.boton_menu.setText("Menú" if width == 0 else "")
        self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
        self.animacion.setStartValue(width)
        self.animacion.setEndValue(extender)
        self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
        self.animacion.setDuration(300)
        self.animacion.start()

        self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
        self.animacionb.setStartValue(width)
        self.animacionb.setEndValue(extender)
        self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
        self.animacionb.setDuration(300)
        self.animacionb.start()