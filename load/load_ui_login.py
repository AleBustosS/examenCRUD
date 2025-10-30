from PyQt5 import QtWidgets, uic
class Load_ui_login(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/iniciar_sesion.ui", self)
        self.show()

        self.sesion_activa = False

       
        self.login_btn.clicked.connect(self.validar_login)
        self.cancel_btn.clicked.connect(lambda: self.close())
        self.catalog_product_btn.clicked.connect(self.abrir_productos)
        self.catalog_client_btn.clicked.connect(self.abrir_clientes)


        cerrar_btn = self.findChild(QtWidgets.QPushButton, "cerrar_sesion_btn")
        if cerrar_btn:
            cerrar_btn.clicked.connect(self.cerrar_sesion)

    def validar_login(self):
        usuario = self.user_edit.text()
        contrasena = self.pass_edit.text()

        if usuario == "admin" and contrasena == "1234":
            self.sesion_activa = True
            page_menu = self.findChild(QtWidgets.QWidget, "page_2")
            self.stackedWidget.setCurrentWidget(page_menu)
        else:
            QtWidgets.QMessageBox.warning(self, "Error", "Usuario o contraseña incorrectos")

    def abrir_productos(self):
        if not self.sesion_activa:
            QtWidgets.QMessageBox.warning(self, "Acceso denegado", "Debes iniciar sesión primero.")
            return
        from load.load_ui_productos import Load_ui_productos
        self.productos_window = Load_ui_productos(self)  
        self.productos_window.show()
        self.hide()  

    def abrir_clientes(self):
        if not self.sesion_activa:
            QtWidgets.QMessageBox.warning(self, "Acceso denegado", "Debes iniciar sesión primero.")
            return
        from load.load_ui_clientes import Load_ui_clientes
        self.clientes_window = Load_ui_clientes(self)  
        self.clientes_window.show()
        self.hide()  

    def cerrar_sesion(self):
        if self.sesion_activa:
            self.sesion_activa = False
            self.user_edit.clear()
            self.pass_edit.clear()
          
            self.show()
            page_login = self.findChild(QtWidgets.QWidget, "page")
            self.stackedWidget.setCurrentWidget(page_login)
            QtWidgets.QMessageBox.information(self, "Sesión cerrada", "Has cerrado sesión correctamente.")
        else:
            QtWidgets.QMessageBox.warning(self, "Aviso", "No hay sesión activa.")
