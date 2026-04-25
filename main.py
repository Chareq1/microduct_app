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
    QListWidget,
    QAbstractItemView,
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

        # FORM - INSTALLATION MODE (single / bundle)
        mode_label = QLabel("Tryb prowadzenia:")
        form.addWidget(mode_label, 0, 2)

        self.install_mode = QComboBox()
        self.install_mode.addItems([
            "Automatyczny",
            "Pojedyncza mikrorurka",
            "Pakiet mikrorurek"
        ])
        form.addWidget(self.install_mode, 1, 2)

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
        form.addWidget(bends_label, 2, 2)

        self.bends = QSpinBox()
        self.bends.setRange(0, 1000)
        self.bends.setValue(0)
        form.addWidget(self.bends, 3, 2)

        # FORM - CONNECTION TYPE
        connection_label = QLabel("Typ połączenia:")
        form.addWidget(connection_label, 4, 1)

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
        form.addWidget(self.connection_type, 5, 1)

        # FORM - SURFACE TYPE (for buried installation)
        self.surface_type_label = QLabel("Typ powierzchni:")
        form.addWidget(self.surface_type_label, 4, 2)

        self.surface_type = QComboBox()
        self.surface_type.addItems([
            "Ziemia",
            "Trawa",
            "Kostka brukowa",
            "Asfalt",
            "Beton",
            "Inne",
        ])
        form.addWidget(self.surface_type, 5, 2)

        # FORM - CLEARANCE RULES (multi-select)
        self.clearance_label = QLabel("Sąsiednie sieci (minimalne odległości):")
        form.addWidget(self.clearance_label, 6, 0)

        self.clearance_label_to_key = {
            "Gaz": "gaz",
            "Woda": "woda",
            "Kanalizacja": "kanalizacja",
            "Energia NN": "energia_nn",
            "Energia SN": "energia_sn",
            "Ciepłociąg": "ciepłociąg",
        }

        self.clearance_multiselect = QListWidget()
        self.clearance_multiselect.setSelectionMode(QAbstractItemView.MultiSelection)
        self.clearance_multiselect.addItems(list(self.clearance_label_to_key.keys()))
        self.clearance_multiselect.setMaximumHeight(175)
        form.addWidget(self.clearance_multiselect, 7, 0, 1, 3)

        # FORM - ATMOSPHERIC CONDITIONS (split into separate fields)
        self.atmospheric_title = QLabel("Warunki atmosferyczne")
        self.atmospheric_title.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.atmospheric_title.setContentsMargins(0, 10, 0, 5)
        form.addWidget(self.atmospheric_title, 8, 0, 1, 2)

        self.temperature_label = QLabel("Temperatura:")
        form.addWidget(self.temperature_label, 9, 1)

        self.temperature_condition = QComboBox()
        self.temperature_condition.addItems(["Normalna", "Ekstremalna"])
        form.addWidget(self.temperature_condition, 10, 1)

        self.humidity_label = QLabel("Wilgotność:")
        form.addWidget(self.humidity_label, 9, 0)

        self.humidity_condition = QComboBox()
        self.humidity_condition.addItems(["Normalna", "Ekstremalna"])
        form.addWidget(self.humidity_condition, 10, 0)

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

        # CONNECT SIGNALS
        self.environment.currentTextChanged.connect(self._update_environment_fields)
        self.installation_type.currentTextChanged.connect(self._update_existing_installation_fields)

        # INITIAL FIELD VISIBILITY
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

        # SURFACE TYPE
        self.surface_type_label.setVisible(is_buried)
        self.surface_type.setVisible(is_buried)

        # ATMOSPHERIC CONDITIONS
        show_atmospheric = not is_building
        self.atmospheric_title.setVisible(show_atmospheric)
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


    def _get_rule_by_range(self, value, rules_dict, key_name):
        for key, rule in rules_dict.items():
            if "max_fill_percent" == key:
                continue

            if "+" in key:
                start = float(key.replace("+", ""))
                if value >= start:
                    return rule.get(key_name)

            elif "-" in key:
                start, end = map(float, key.split("-"))
                if start <= value <= end:
                    return rule.get(key_name)

            elif str(int(value)) == key:
                return rule.get(key_name)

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
        install_mode = self.install_mode.currentText()

        temperature = (
            self.temperature_condition.currentText()
            if self.temperature_condition.isVisible()
            else "Normalna"
        )
        humidity = (
            self.humidity_condition.currentText()
            if self.humidity_condition.isVisible()
            else "Normalna"
        )

        result = []
        required_elements = []

        # SURFACE, ENVIRONMENT AND CONNECTION RULES
        env_rule = self.rules.get("environment_rules", {}).get(environment, {})
        connection_rule = self.rules.get("connection_rules", {}).get(connection, {})

        # Reguły powierzchni mają sens tylko dla instalacji wkopanej.
        if environment == "Wkopany":
            surface_rule = self.rules.get("surface_rules", {}).get(surface, {})
        else:
            surface_rule = {}

        # BUNDLES
        bundle = None
        single_mode = False

        if install_mode == "Pojedyncza mikrorurka":
            single_mode = True
        elif install_mode == "Pakiet mikrorurek":
            bundle = self._get_rule_by_range(
                cable_count,
                self.rules.get("cable_count_rules", {}),
                "bundle"
            )
        else:  # Automatyczny
            if cable_count == 1:
                single_mode = True
            else:
                bundle = self._get_rule_by_range(
                    cable_count,
                    self.rules.get("cable_count_rules", {}),
                    "bundle"
                )

        # DIAMETER
        recommended_microduct = None
        for key, value in self.rules.get("cable_diameter_rules", {}).items():
            if "+" in key:
                start = float(key.replace("+", ""))
                if cable_diameter >= start:
                    recommended_microduct = value.get("microduct")
            else:
                start, end = map(float, key.split("-"))
                if start <= cable_diameter < end:
                    recommended_microduct = value.get("microduct")
                    break

        # LENGTH
        install_method = self._get_rule_by_range(
            length,
            self.rules.get("length_rules", {}),
            "method"
        )

        length_elements = self._get_rule_by_range(
            length,
            self.rules.get("length_rules", {}),
            "required_elements"
        ) or []

        # BENDS
        bend_type = self._get_rule_by_range(
            bends,
            self.rules.get("bend_rules", {}),
            "microduct_type"
        )

        bend_elements = self._get_rule_by_range(
            bends,
            self.rules.get("bend_rules", {}),
            "required_elements"
        ) or []

        # MATERIAL
        material = surface_rule.get(
            "microduct_material",
            env_rule.get("default_material", "HDPE")
        )

        microduct_type = bend_type or surface_rule.get(
            "microduct_type",
            env_rule.get("default_type", "Standardowa")
        )
        preferred_method = surface_rule.get("preferred_method") or env_rule.get("preferred_method")

        # ATMOSPHERIC
        atmospheric = self.rules.get("atmospheric_rules", {})

        temp_rule = atmospheric.get("temperature", {}).get(temperature, {})
        required_elements.extend(temp_rule.get("required_elements", []))

        humidity_rule = atmospheric.get("humidity", {}).get(humidity, {})
        required_elements.extend(humidity_rule.get("required_elements", []))

        # ELEMENTS
        required_elements.extend(surface_rule.get("required_elements", []))

        # CONNECTION
        required_elements.extend(connection_rule.get("required_elements", []))

        # LENGTH
        required_elements.extend(length_elements)

        # BENDS
        required_elements.extend(bend_elements)

        # BUILDING
        if environment == "Budynek" or connection == "Mikrorurka-budynek":
            building_rule = self.rules.get("building_entry_rules", {})
            required_elements.extend(
                building_rule.get("required_elements", [])
            )

        # DUPLICATES
        unique_elements = []
        for item in required_elements:
            if item not in unique_elements:
                unique_elements.append(item)

        result.append("=== Dobór mikrokanalizacji ===")
        result.append(f"Liczba kabli: {cable_count}")
        result.append(f"Średnica kabla: {cable_diameter:.1f} mm")
        result.append(f"Rekomendowana mikrorurka: {recommended_microduct}")
        if single_mode:
            result.append("Konfiguracja: Pojedyncza mikrorurka")
        else:
            result.append(f"Konfiguracja: Pakiet ({bundle})")
        result.append(f"Materiał: {material}")
        result.append(f"Typ mikrorurki: {microduct_type}")
        if preferred_method:
            result.append(f"Preferowana metoda (warunki): {preferred_method}")
        result.append(f"Metoda instalacji (długość): {install_method}")


        if environment == "Wkopany" and surface_rule.get("min_depth_m"):
            result.append(
                f"Minimalna głębokość ułożenia: {surface_rule['min_depth_m']} m"
            )

        clearance_rules = self.rules.get("clearance_rules", {})
        clearance_distances = clearance_rules.get("minimal_distances_m", {})
        selected_network_labels = [
            item.text() for item in self.clearance_multiselect.selectedItems()
        ]
        if selected_network_labels:
            result.append("")
            result.append("=== Minimalne odległości od innych sieci ===")
            for label in selected_network_labels:
                key = self.clearance_label_to_key.get(label)
                distance = clearance_distances.get(key)
                if distance is not None:
                    result.append(f"{label}: {distance} m")

        result.append("")
        result.append("=== Wymagane elementy ===")

        for element in unique_elements:
            result.append(f"• {element}")

        # INSTALLATION
        if installation_type == "Montaż do istniejącej":
            channel_diameter = self.channel_diameter.value()
            occupancy = self.occupancy.value()

            result.append("\n=== Istniejąca kanalizacja ===")
            result.append(f"Średnica istniejącego kanału: {channel_diameter:.1f} mm")
            result.append(f"Obecne zapełnienie: {occupancy}%")

            max_fill = self.rules.get("occupancy_rules", {}).get("max_fill_percent", 70)

            additional_fill = (cable_diameter / channel_diameter) * 100
            predicted_fill = occupancy + additional_fill

            result.append(
                f"Szacowane zapełnienie po dołożeniu: {predicted_fill:.1f}%"
            )

            if predicted_fill > max_fill:
                result.append(
                    f"⚠ Przekroczono dopuszczalne zapełnienie {max_fill}%"
                )
                result.append(
                    "Zalecenie: zastosować większy kanał lub nową rurę osłonową"
                )
            else:
                result.append(
                    f"✓ Zapełnienie mieści się w limicie {max_fill}%"
                )

        self.result_box.setPlainText("\n".join(result))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    icon_path = resource_path("assets/optical-fiber.ico")
    if icon_path:
        app.setWindowIcon(QIcon(icon_path))

    window = MicroductApp()
    window.show()
    sys.exit(app.exec())
