
from PyQt6 import QtWidgets
from my_ui import Ui_mainWindow
# from sql import inserts

# clase jugadores


class Jugadores():
    _contador_id = 0

    def __init__(self, nombre):
        Jugadores._contador_id += 1
        self.id = Jugadores._contador_id
        self.nombre = nombre
        self.torneos_ganados = 0


class Torneos():
    _contador_id = 0

    def __init__(self):
        Torneos._contador_id += 1
        self.id = Torneos._contador_id


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_mainWindow()
        self.ui.setupUi(self)

        # seteando la pagina de inicio como la primera en ejecutarse
        self.ui.stackedWidget.setCurrentWidget(self.ui.page_inicio)

        # conectando el botón crear torneo
        self.ui.boton_crear_torneo.clicked.connect(self.click_en_crear_torneo)

        # conectando el botón de 8jugadores
        self.ui.boton_8jugadores.clicked.connect(self.click_8jugadores)

        # conectando boton de siguiente
        self.ui.bton_siguiente.clicked.connect(self.click_siguiente)

        # conectando boton de siguiente
        self.ui.empezar_btn.clicked.connect(self.click_empezar)

        # conectando a botones de ganadores
        self.ui.ganador_btn1.clicked.connect(self.click_ganador)
        self.ui.ganador_btn2.clicked.connect(self.click_ganador)

        # conectando botones de nextmatch
        self.ui.siguiente_partido_btn.clicked.connect(
            self.click_siguiente_partido)

        # conectando botón de finalizar torneo
        self.ui.finalizar_torneo.clicked.connect(
            self.ir_inicio)

        # conectando botón de rankings
        self.ui.boton_rankings.clicked.connect(
            self.click_rankings)

        # boton para salir de rankings
        self.ui.atras_btn_3.clicked.connect(
            self.ir_inicio)

        # boton para ir a torneos en curso
        self.ui.boton_torneos_curso.clicked.connect(
            self.click_torneos_en_curso)

        # boton para salir de torneos en curso
        self.ui.atras_btn_2.clicked.connect(
            self.ir_inicio)

        # conectar boton de proyectar pantalla
        self.ui.boton_proyectar_pantalla.clicked.connect(
            self.click_proyectar_pantalla)

        # boton para salir de proyectar pantalla
        self.ui.atras_btn.clicked.connect(
            self.ir_inicio)

    def ir_inicio(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.page_inicio)

    def click_en_crear_torneo(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.page_modalidad)

    def click_8jugadores(self):
        self.ui.stackedWidget.setCurrentWidget(
            self.ui.page_registrar_8jugadores)
        # self.torneo = Torneos()

    def click_siguiente(self):
        self.ui.stackedWidget.setCurrentWidget(
            self.ui.page_vista_general_de_torneo)

    def click_empezar(self):
        self.ui.stackedWidget.setCurrentWidget(
            self.ui.page_match)

    def click_ganador(self):
        self.ui.stackedWidget.setCurrentWidget(
            self.ui.page_next_match)

    def click_siguiente_partido(self):
        self.ui.stackedWidget.setCurrentWidget(
            self.ui.page_winning)

    def click_rankings(self):
        self.ui.stackedWidget.setCurrentWidget(
            self.ui.page_rankings)

    def click_torneos_en_curso(self):
        self.ui.stackedWidget.setCurrentWidget(
            self.ui.page_torneos_encurso)

    def click_proyectar_pantalla(self):
        self.ui.stackedWidget.setCurrentWidget(
            self.ui.page_proyectar)

    # método para registrar jugadores
    # def registrar_8jugadores(self):
    #     jugadores_lista = []
    #     if len(jugadores_lista) < 8:
    #         j = self.ui.nombre_jugador.text()
    #         jugador = Jugadores(j)
    #         inserts.insertar_jugadores(
    #             self.torneo.id, jugador.id, jugador.nombre)
    #         self.ui.nombre_jugador.clear()
    #     else:
    #         self.ui.stackedWidget.setCurrentWidget(
    #             self.ui.page_vista_general_de_torneo)


app = QtWidgets.QApplication([])
window = MainWindow()
window.show()
app.exec()
