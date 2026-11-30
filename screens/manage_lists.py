"""Pantalla para administrar categorías, métodos de pago y proveedores."""
from kivy.app import App
from kivy.properties import ListProperty
from kivy.uix.screenmanager import Screen

from screens.widgets import NameRow
from utils.ui import show_message

# Texto del selector -> nombre real de la tabla en la base de datos
LISTS = {
    "Categorías": "categories",
    "Métodos de pago": "payment_methods",
    "Proveedores": "suppliers",
}


class ManageListsScreen(Screen):
    """Muestra y modifica la lista elegida en el selector."""
    list_labels = ListProperty(list(LISTS.keys()))

    def on_pre_enter(self, *args):
        """Al entrar a la pantalla, redibuja la lista."""
        self.refresh()

    def current_table(self):
        """Devuelve la tabla correspondiente a la lista elegida."""
        return LISTS[self.ids.list_selector.text]

    def refresh(self):
        """Lee la lista desde la base de datos y crea una fila por elemento."""
        if "names_box" not in self.ids:
            return  # la pantalla todavía se está construyendo
        box = self.ids.names_box
        box.clear_widgets()
        db = App.get_running_app().db
        for name_id, name in db.list_names(self.current_table()):
            box.add_widget(NameRow(name_id=name_id, item_name=name))

    def add(self):
        """Agrega el nombre escrito; avisa si está vacío o repetido."""
        name = self.ids.new_name.text
        if not App.get_running_app().db.add_name(self.current_table(), name):
            show_message("No se pudo agregar", "El nombre está vacío o ya existe.")
            return
        self.ids.new_name.text = ""
        self.refresh()