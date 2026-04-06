import os.path
import sys
import json

from PySide6.QtGui import (
    QIcon,
    QPixmap,
    QFont,
    QFontDatabase
)
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QGridLayout,
    QComboBox,
    QSpinBox,
    QCheckBox,
    QPushButton,
    QTextEdit,
    QMessageBox,
)


class MicroductApp(QWidget):
    def __init__(self):
        super().__init__()

        # WINDOW TITLE AND SIZE
        self.setWindowTitle("Aplikacja do doboru elementów mikrokanalizacji")
        self.resize(900, 650)

        # FONTS


        # ICON
        here = os.path.dirname(__file__)
        iconFid = os.path.join(here, 'assets/optical-fiber.png')
        self.setWindowIcon(QIcon(iconFid))

        # MAIN LAYOUT
        main_layout = QVBoxLayout()

        # MAIN TITLE
        title = QLabel("Aplikacja do klasyfikacji i doboru składników mikrokanalizacji")
        title.setStyleSheet("font-size: 18px; font-weight: bold; font-family: Helvetica, Arial, sans-serif;")
        main_layout.addWidget(title)

        # FORM
        form = QGridLayout()

        self.investment_type = QComboBox()
        self.investment_type.addItems([
            "Nowa instalacja",
            "Montaż do istniejącej",
        ])
        form.addWidget(self.investment_type, 0, 0)

        self.method = QComboBox()
        self.method.addItems([
            "Wdmuchiwanie",
            "Przeciąganie",
            "Ręczna",
        ])
        form.addWidget(self.method, 0, 1)

        self.environment = QComboBox()
        self.environment.addItems([
            "Ziemia",
            "Kanał kablowy",
            "Budynek",
            "Studnia",
            "Most / estakada",
        ])
        form.addWidget(self.environment, 1, 0)

        self.length_spin = QSpinBox()
        self.length_spin.setRange(1, 10000)
        self.length_spin.setValue(300)
        self.length_spin.setSuffix(" m")
        form.addWidget(self.length_spin, 1, 1)

        self.cable_count = QSpinBox()
        self.cable_count.setRange(1, 200)

        self.future_expansion = QCheckBox("Przewidywana rozbudowa")
        self.uv = QCheckBox("Ekspozycja UV")

        self.connection_type = QComboBox()
        self.connection_type.addItems([
            "Brak",
            "mikrokabel-kabel",
        ])

        self.microcable_type = QComboBox()
        self.microcable_type.addItems([
            "Jednomodowy",
            "Wielomodowy",
        ])

        self.backbone_type = QComboBox()
        self.backbone_type.addItems([
            "Jednomodowy",
            "Wielomodowy",
        ])

        self.splice_location = QComboBox()
        self.splice_location.addItems([
            "Brak",
            "Studnia",
            "Budynek",
        ])

        self.fiber_mismatch = QCheckBox("Różna liczba włókien")
        #
        # form.addRow("Typ inwestycji:", self.investment_type)
        # form.addRow("Metoda instalacji:", self.method)
        # form.addRow("Środowisko:", self.environment)
        # form.addRow("Długość odcinka:", self.length_spin)
        # form.addRow("Liczba kabli:", self.cable_count)
        # form.addRow("", self.future_expansion)
        # form.addRow("", self.uv)
        # form.addRow("Typ połączenia:", self.connection_type)
        # form.addRow("Typ mikrokabla:", self.microcable_type)
        # form.addRow("Typ kabla magistralnego:", self.backbone_type)
        # form.addRow("Miejsce połączenia:", self.splice_location)
        # form.addRow("", self.fiber_mismatch)

        main_layout.addLayout(form)

        # BUTTONS
        button_layout = QHBoxLayout()

        self.calculate_btn = QPushButton("Dobierz elementy")
        self.calculate_btn.clicked.connect(self.evaluate_rules)

        self.export_btn = QPushButton("Eksportuj reguły JSON")
        self.export_btn.clicked.connect(self.evaluate_rules)

        button_layout.addWidget(self.calculate_btn)
        button_layout.addWidget(self.export_btn)
        #main_layout.addLayout(button_layout)

        # RESULT
        self.result_box = QTextEdit()
        self.result_box.setReadOnly(True)
        main_layout.addWidget(self.result_box)

        self.setLayout(main_layout)

    def evaluate_rules(self):
        pass


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MicroductApp()
    window.show()
    sys.exit(app.exec())
