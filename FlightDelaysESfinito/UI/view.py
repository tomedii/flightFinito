from cProfile import label
import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Template application using MVC and DAO"
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.DARK
        # controller (it is not initialized. Must be initialized in the main, after the controller is created)
        self._controller = None
        # graphical elements
        self._title = None
        self.txt1 = None
        self._txtInCmin= None
        self._btnAnalizza = None
        self.txt2 = None
        self._ddAeroportoP = None
        self._btnConnessi = None
        self.txt3 = None
        self._ddAeroportoD = None
        self.txt4 = None
        self._txtInTratteMax = None
        self.handleCerca = None


    def load_interface(self):
        self._page.bgcolor = ft.colors.WHITE
        # title
        self._title = ft.Text("2025 flights", color="blue", size=24)
        self._page.controls.append(self._title)

        #row1
        self.txt1 = ft.Text("# compagnie minimo", color="black")
        self._txtInCmin = ft.TextField(label="n Compagnie min")
        self._btnAnalizza = ft.ElevatedButton(text="Analizza aeroporti",color="black", bgcolor="grey",
                                              on_click=self._controller.handleAnalizza)
        row1 = ft.Row([
            ft.Container(self.txt1, width=250),
            ft.Container(self._txtInCmin, width=250),
            ft.Container(self._btnAnalizza, width=250)],
            alignment=ft.MainAxisAlignment.CENTER)

        #row2
        self.txt2 = ft.Text("Aeroporto di partenza", color="black")
        self._ddAeroportoP = ft.Dropdown(label="aeroporto di partenza")
        self._btnConnessi = ft.ElevatedButton(text="aeroporti connessi", color="black", bgcolor="grey",
                                              on_click=self._controller.handleConnessi)
        row2 = ft.Row([
            ft.Container(self.txt2, width=250),
            ft.Container(self._ddAeroportoP, width=250),
            ft.Container(self._btnConnessi, width=250)],
            alignment=ft.MainAxisAlignment.CENTER)

        # row3
        self.txt3 = ft.Text("Aeroporto di destinazione", color="black")
        self._ddAeroportoD = ft.Dropdown(label="aeroporto di destinazione")
        row3 = ft.Row([
            ft.Container(self.txt3, width=250),
            ft.Container(self._ddAeroportoD, width=250)],
            alignment=ft.MainAxisAlignment.CENTER)

        # row4
        self.txt4 = ft.Text("numero tratte massimo", color="black")
        self._txtInTratteMax = ft.TextField(label="aeroporto di partenza")
        self._btnCerca = ft.ElevatedButton(text="Cerca itinerario", color="black", bgcolor="grey",
                                              on_click=self._controller.percorso)
        row4 = ft.Row([
            ft.Container(self.txt4, width=250),
            ft.Container(self._txtInTratteMax, width=250),
            ft.Container(self._btnCerca, width=250)],
            alignment=ft.MainAxisAlignment.CENTER)

        #row5
        #self.txt_result = ft.Text("", color="black")


        self._page.controls.append(row1)
        self._page.controls.append(row2)
        self._page.controls.append(row3)
        self._page.controls.append(row4)
        #self._page.controls.append(self.txt_result)

        self._page.update()



    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def create_alert(self, message):
        dlg = ft.AlertDialog(title=ft.Text(message))
        self._page.dialog = dlg
        dlg.open = True
        self._page.update()

    def update_page(self):
        self._page.update()
