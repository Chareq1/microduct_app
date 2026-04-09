import os.path
import sys
import json

from PySide6.QtGui import (
    QIcon,
    QFont,
    QFontDatabase
)
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QComboBox,
    QSpinBox,
    QDoubleSpinBox,
    QPushButton,
    QTextEdit,
    QFileDialog,
    QMessageBox,
)


def resource_path(relative_path):
    try:
        if getattr(sys, 'frozen', False):
            base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
        else:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)
    except Exception as e:
        print(f"Error accessing resource: {e}")
        return None


class MicroductApp(QWidget):
    def __init__(self):
        super().__init__()

        with open(resource_path("rules.json"), "r", encoding="utf-8") as f:
            self.rules = json.load(f)

        # WINDOW TITLE AND SIZE
        self.setWindowTitle("Aplikacja do klasyfikacji i doboru elementów mikrokanalizacji")
        self.resize(900, 650)

        # FONTS
        font_path = resource_path("assets/fonts/Ubuntu-Regular.ttf")
        if font_path:
            QFontDatabase.addApplicationFont(font_path)
        ubuntu_font = QFont("Ubuntu", 10)
        self.setFont(ubuntu_font)

        # ICON
        icon_path = resource_path("assets/optical-fiber.ico")
        if icon_path:
            self.setWindowIcon(QIcon(icon_path))

        # MAIN LAYOUT
        main_layout = QVBoxLayout()

        # TITLE
        title = QLabel("Ogólne")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        title.setContentsMargins(0, 0, 0, 5)
        main_layout.addWidget(title)

        # FORM
        form = QGridLayout()

        # FORM - LENGTH
        length_label = QLabel("Długość odcinka:")
        form.addWidget(length_label, 0, 0)

        self.length_spin = QSpinBox()
        self.length_spin.setRange(1, 10000)
        self.length_spin.setValue(300)
        self.length_spin.setSuffix(" m")
        form.addWidget(self.length_spin, 1, 0)

        # FORM - CABLE COUNT
        cable_count_label = QLabel("Ilość kabli:")
        form.addWidget(cable_count_label, 0, 1)

        self.cable_count = QSpinBox()
        self.cable_count.setRange(1, 200)
        self.cable_count.setValue(1)
        form.addWidget(self.cable_count, 1, 1)

        # FORM - TYPE OF INSTALLATION
        installation_label = QLabel("Rodzaj instalacji:")
        form.addWidget(installation_label, 2, 0)

        self.installation_type = QComboBox()
        self.installation_type.addItems([
            "Nowa instalacja",
            "Montaż do istniejącej",
        ])
        form.addWidget(self.installation_type, 3, 0)

        # FORM - CABLE DIAMETER
        cable_diameter_label = QLabel("Średnica kabla:")
        form.addWidget(cable_diameter_label, 2, 1)

        self.cable_diameter = QDoubleSpinBox()
        self.cable_diameter.setRange(1.0, 200.0)
        self.cable_diameter.setValue(10.0)
        self.cable_diameter.setDecimals(1)
        self.cable_diameter.setSuffix(" mm")
        form.addWidget(self.cable_diameter, 3, 1)

        # FORM - ENVIRONMENT
        environment_label = QLabel("Typ środowiska:")
        form.addWidget(environment_label, 4, 0)

        self.environment = QComboBox()
        self.environment.addItems([
            "Wkopany",
            "Kanał kablowy",
            "Naziemnie",
            "Budynek",
        ])
        form.addWidget(self.environment, 5, 0)

        # FORM - BENDS / TURNS
        bends_label = QLabel("Ilość zgięć / łuków:")
        form.addWidget(bends_label, 4, 1)

        self.bends = QSpinBox()
        self.bends.setRange(0, 1000)
        self.bends.setValue(0)
        form.addWidget(self.bends, 5, 1)

        # FORM - CONNECTION TYPE
        connection_label = QLabel("Typ połączenia:")
        form.addWidget(connection_label, 6, 0)

        self.connection_type = QComboBox()
        self.connection_type.addItems([
            "Brak",
            "Mikrokabel-kabel",
            "Mikrorurka-mikrorurka",
            "Mikrorurka-rura osłonowa",
            "Mikrokabel-mikrokabel",
            "Rozgałęzienie / trójnik",
            "Przejście szczelne przez ścianę",
            "Mikrorurka-peszel",
            "Mikrorurka-studnia",
            "Rura osłonowa-rura osłonowa",
            "Mikrorurka-koryto kablowe",
            "Mikrorurka-przepust budynkowy",
            "Mikrorurka-szafa teletechniczna",
            "Mikrorurka-studnia kablowa",
            "Mikrorurka-rozdzielacz",
            "Mikrokabel-przełącznica"
        ])
        form.addWidget(self.connection_type, 7, 0)

        # FORM - SURFACE TYPE (for buried installation)
        self.surface_type_label = QLabel("Typ powierzchni:")
        form.addWidget(self.surface_type_label, 6, 1)

        self.surface_type = QComboBox()
        self.surface_type.addItems([
            "Ziemia",
            "Trawa",
            "Kostka brukowa",
            "Asfalt",
            "Beton",
            "Inne",
        ])
        form.addWidget(self.surface_type, 7, 1)

        # FORM - ATMOSPHERIC CONDITIONS (split into separate fields)
        self.atmospheric_title = QLabel("Warunki atmosferyczne")
        self.atmospheric_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.atmospheric_title.setContentsMargins(0, 10, 0, 5)
        form.addWidget(self.atmospheric_title, 8, 0, 1, 2)

        self.uv_label = QLabel("Ekspozycja UV:")
        form.addWidget(self.uv_label, 9, 0)

        self.uv_exposure = QComboBox()
        self.uv_exposure.addItems(["Nie", "Tak"])
        form.addWidget(self.uv_exposure, 10, 0)

        self.temperature_label = QLabel("Temperatura:")
        form.addWidget(self.temperature_label, 9, 1)

        self.temperature_condition = QComboBox()
        self.temperature_condition.addItems(["Normalna", "Ekstremalna"])
        form.addWidget(self.temperature_condition, 10, 1)

        self.humidity_label = QLabel("Wilgotność:")
        form.addWidget(self.humidity_label, 11, 0)

        self.humidity_condition = QComboBox()
        self.humidity_condition.addItems(["Normalna", "Ekstremalna"])
        form.addWidget(self.humidity_condition, 12, 0)

        # FORM - EXISTING CHANNEL DIAMETER (hidden by default)
        self.installation_title = QLabel("Istniejąca instalacja - parametry")
        self.installation_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.installation_title.setContentsMargins(0, 10, 0, 5)
        form.addWidget( self.installation_title, 13, 0, 1, 2)

        self.channel_diameter_label = QLabel("Średnica istniejącego kanału:")
        form.addWidget(self.channel_diameter_label, 14, 0)
        self.channel_diameter = QDoubleSpinBox()
        self.channel_diameter.setRange(5.0, 500.0)
        self.channel_diameter.setValue(50.0)
        self.channel_diameter.setDecimals(1)
        self.channel_diameter.setSuffix(" mm")
        form.addWidget(self.channel_diameter, 15, 0)

        # FORM - INSTALLATION OCCUPANCY (hidden by default)
        self.occupancy_label = QLabel("Zajętość instalacji:")
        form.addWidget(self.occupancy_label, 14, 1)

        self.occupancy = QSpinBox()
        self.occupancy.setRange(0, 100)
        self.occupancy.setValue(0)
        self.occupancy.setSuffix(" %")
        form.addWidget(self.occupancy, 15, 1)

        main_layout.addLayout(form)

        # Connect signals for conditional visibility
        self.environment.currentTextChanged.connect(self._update_environment_fields)
        self.installation_type.currentTextChanged.connect(self._update_existing_installation_fields)

        # Initial visibility state
        self._update_environment_fields()
        self._update_existing_installation_fields()

        # BUTTONS
        button_layout = QHBoxLayout()

        self.calculate_btn = QPushButton("Dobierz elementy")
        self.calculate_btn.clicked.connect(self.evaluate_rules)

        self.save_btn = QPushButton("Zapisz wygenerowane dane")
        self.save_btn.setEnabled(False)
        self.save_btn.clicked.connect(self.save_generated_data)

        # RESULT
        self.result_box = QTextEdit()
        self.result_box.setReadOnly(True)
        self.result_box.textChanged.connect(self._update_save_button_state)
        main_layout.addWidget(self.result_box)

        # BUTTONS
        button_layout.addWidget(self.calculate_btn)
        button_layout.addWidget(self.save_btn)
        main_layout.addLayout(button_layout)

        self.setLayout(main_layout)
        self._update_save_button_state()


    def _update_environment_fields(self):
        selected_environment = self.environment.currentText()
        is_building = selected_environment == "Budynek"
        is_buried = selected_environment == "Wkopany"

        # Surface type is relevant only for buried routes.
        self.surface_type_label.setVisible(is_buried)
        self.surface_type.setVisible(is_buried)

        # Atmospheric inputs are hidden only for indoor routes.
        show_atmospheric = not is_building
        self.atmospheric_title.setVisible(show_atmospheric)
        self.uv_label.setVisible(show_atmospheric)
        self.uv_exposure.setVisible(show_atmospheric)
        self.temperature_label.setVisible(show_atmospheric)
        self.temperature_condition.setVisible(show_atmospheric)
        self.humidity_label.setVisible(show_atmospheric)
        self.humidity_condition.setVisible(show_atmospheric)

    def _update_existing_installation_fields(self):
        is_existing = self.installation_type.currentText() == "Montaż do istniejącej"

        self.installation_title.setVisible(is_existing)
        self.channel_diameter_label.setVisible(is_existing)
        self.channel_diameter.setVisible(is_existing)
        self.occupancy_label.setVisible(is_existing)
        self.occupancy.setVisible(is_existing)

    def _update_save_button_state(self):
        has_result = bool(self.result_box.toPlainText().strip())
        self.save_btn.setEnabled(has_result)

    def save_generated_data(self):
        data = self.result_box.toPlainText().strip()
        if not data:
            self._update_save_button_state()
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Zapisz wygenerowane dane",
            "wynik_mikrokanalizacja.txt",
            "Pliki tekstowe (*.txt);;Wszystkie pliki (*)",
        )

        if not file_path:
            return

        try:
            with open(file_path, "w", encoding="utf-8") as output_file:
                output_file.write(data)
            QMessageBox.information(self, "Zapisano", "Wygenerowane dane zostały zapisane.")
        except Exception as exc:
            QMessageBox.critical(self, "Błąd zapisu", f"Nie udało się zapisać pliku:\n{exc}")

    def _get_rule_by_range(self, value, rules_dict, value_key):
        for key, rule in rules_dict.items():
            if "+" in key:
                start = int(key.replace("+", ""))
                if value >= start:
                    return rule.get(value_key)
            elif "-" in key:
                start, end = map(int, key.split("-"))
                if start <= value <= end:
                    return rule.get(value_key)
            elif str(value) == key:
                return rule.get(value_key)
        return None


    def evaluate_rules(self):
        cable_count = self.cable_count.value()
        cable_diameter = self.cable_diameter.value()
        bends = self.bends.value()
        length = self.length_spin.value()

        surface = self.surface_type.currentText()
        environment = self.environment.currentText()
        connection = self.connection_type.currentText()
        installation_type = self.installation_type.currentText()

        surface_rule = self.rules["surface_rules"].get(surface, {})
        env_rule = self.rules["environment_rules"].get(environment, {})
        connection_rule = self.rules["connection_rules"].get(connection, {})

        bundle = self._get_rule_by_range(
            cable_count,
            self.rules["cable_count_rules"],
            "bundle"
        )

        recommended_microduct = None
        for key, value in self.rules["cable_diameter_rules"].items():
            if "+" in key:
                start = float(key.replace("+", ""))
                if cable_diameter >= start:
                    recommended_microduct = value["recommended_microduct"]

            else:
                start, end = map(float, key.split("-"))
                if start <= cable_diameter < end:
                    recommended_microduct = value["recommended_microduct"]
                    break

        bend_type = self._get_rule_by_range(
            bends,
            self.rules["bend_rules"],
            "microduct_type"
        )

        bend_elements = self._get_rule_by_range(
            bends,
            self.rules["bend_rules"],
            "extra_elements"
        ) or []

        material = surface_rule.get(
            "microduct_material",
            env_rule.get("default_material", "HDPE")
        )

        microduct_type = bend_type or surface_rule.get(
            "microduct_type",
            env_rule.get("default_type", "Standardowa")
        )

        method = surface_rule.get("installation_method", "Dobór indywidualny")
        min_depth = surface_rule.get("min_depth_m", "-")

        elements = []
        elements.extend(surface_rule.get("required_elements", []))
        elements.extend(connection_rule.get("elements", []))
        elements.extend(bend_elements)

        temperature_range = "-"

        if environment != "Budynek":
            uv = self.uv_exposure.currentText()
            temperature = self.temperature_condition.currentText()
            humidity = self.humidity_condition.currentText()

            uv_rule = self.rules["atmospheric_rules"]["uv"].get(uv, {})
            temp_rule = self.rules["atmospheric_rules"]["temperature"].get(temperature, {})
            humidity_rule = self.rules["atmospheric_rules"]["humidity"].get(humidity, {})

            if uv_rule.get("material"):
                material = uv_rule["material"]

            elements.extend(uv_rule.get("extra_elements", []))
            elements.extend(temp_rule.get("extra_elements", []))
            elements.extend(humidity_rule.get("extra_elements", []))

            temperature_range = temp_rule.get("range", "-")

        if length > 1000:
            method = "Wdmuchiwanie sekcyjne"
            elements.append("Studnia pośrednia co 500-1000 m")
        elif length > 100:
            method = "Wdmuchiwanie"
        elif bends <= 1:
            method = "Przeciąganie"

        if connection == "Mikrorurka-budynek":
            building_rule = self.rules["building_entry_rules"]["always"]
            elements.extend(building_rule.get("required_elements", []))

        fill_info = ""

        if installation_type == "Montaż do istniejącej":
            channel_diameter = self.channel_diameter.value()
            occupancy = self.occupancy.value()

            occupancy_action = self._get_rule_by_range(
                occupancy,
                self.rules["existing_installation_rules"],
                "action"
            )

            try:
                microduct_outer = float(recommended_microduct.split("/")[0])
                required_space = cable_count * microduct_outer
                max_space = channel_diameter * (
                        self.rules["duct_fill_rules"]["max_fill_percent"] / 100
                )
                if required_space > max_space:
                    fill_info = (
                        f"Przekroczono dopuszczalne zapełnienie 70%: {required_space:.1f} mm > {max_space:.1f} mm"
                        f"Zalecenie: większa rura osłonowa lub mniejszy pakiet."
                    )
                else:
                    fill_info = (
                        f"Zapełnienie poprawne: {required_space:.1f} mm / {max_space:.1f} mm"
                        f"{occupancy_action}"
                    )
            except Exception:
                fill_info = "Nie udało się obliczyć zapełnienia istniejącej kanalizacji."

        # usunięcie duplikatów
        elements = list(dict.fromkeys(elements))

        elements_text = " - ".join(elements)

        result = f"""
            Dobrany materiał: {material}
            Typ mikrorurki: {microduct_type}
            Zalecana mikrorurka: {recommended_microduct}
            Zalecany pakiet: {bundle}
            Metoda montażu: {method}
            Minimalna głębokość układania: {min_depth} m
            Zakres temperatury: {temperature_range}
        
            Wymagane elementy:
            - {elements_text}
        """

        if fill_info:
            result += f"""
            Istniejąca kanalizacja:
            {fill_info}
            """

        self.result_box.setPlainText(result)
        self._update_save_button_state()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    icon_path = resource_path("assets/optical-fiber.ico")
    if icon_path:
        app.setWindowIcon(QIcon(icon_path))

    window = MicroductApp()
    window.show()
    sys.exit(app.exec())
