import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self.testi = []
        self._choiceDDAeropportoP = None
        self._choiceDDAeropportoD = None

    def handleAnalizza(self, e):
        cMinTxt = self._view._txtInCmin.value
        while True:
            try:
                cMinTxt = int(cMinTxt)
            except ValueError:
                if cMinTxt == "":
                    self.testi.clear()
                    self.testi.append(ft.Text("Inserisci un numero", color="black"))
                    self._view._page.add(self.testi[0])
                    self._view._page.update()
                else:
                    self.testi.clear()
                    self.testi.append(ft.Text("Inserisci un numero intero", color="black"))
                    self._view._page.add(self.testi[0])
                    self._view._page.update()
                return True
            else:
                if cMinTxt < 0:
                    self.testi.clear()
                    self.testi.append(ft.Text("Inserisci un numero > 0", color="black"))
                    self._view._page.add(self.testi[0])
                    self._view._page.update()
                    return True
                else:
                    break

        self.testi = []
        self._view._page.update()
        self._model.buildGraph(cMinTxt)

        allNodes = self._model.getAllNodes()
        self.fillDD(allNodes)

        nNodes, nEdges = self._model.getGraphDetails()
        self.testi.append(ft.Text(f"Grafo creato correttamente\nn nodi {nNodes} \nn archi {nEdges}", color="black"))
        self._view._page.add(self.testi[0])
        self._view._page.update()

    def handleConnessi(self, e):
        # if self._choiceDDAeropportoP == None:
        #     self._view.controls.clear()
        #     self._view.controls.append(ft.Text("selezionare un aeroporto dal menu", color="black"))
        #     return
        vicini = self._model.getSortedNeighbors(self._choiceDDAeropportoP)

        self._view.controls.append(ft.Text("ecco i vicini", color="black"))
        for v in vicini:
            self.testi.clear()
            self.testi.append(ft.Text(f"{v[0]}, con peso {v[1]}", color="black"))
            self._view._page.add(self.testi[0])
            self._view._page.update()


#per riempire il dropdown
    def fillDD(self, allNodes):
        for n in allNodes:
            self._view._ddAeroportoP.options.append(ft.dropdown.Option(data = n,
                                                                       key = n.IATA_CODE,
                                                                       on_click = self.pickDDPartenza))
            self._view._ddAeroportoD.options.append(ft.dropdown.Option(data=n,
                                                                       key=n.IATA_CODE,
                                                                       on_click=self.pickDDDestinazione))

    def pickDDPartenza(self, e):
        self._choiceDDAeropportoP = e.control.data
        print("pick partenza = ", self._choiceDDAeropportoP)

    def pickDDDestinazione(self, e):
        self._choiceDDAeropportoD = e.control.data
        print("pick destinazione = ", self._choiceDDAeropportoD)

    def percorso(self, e):
        self.testi = []
        if self._choiceDDAeropportoP == None:
            self.testi.append(ft.Text("Attenzione, selezionare una voce dal menù come partenza"))
            self.pagee(self.testi)
            return

        if self._choiceDDAeropportoD == None:
            self.testi.append(
                ft.Text("Attenzione, selezionare una voce dal menù come destinazione"))
            self.pagee(self.testi)
            return

        path = self._model.getPath(self._choiceDDAeropportoP, self._choiceDDAeropportoD)
        if len(path) == 0:
            self.testi.append(ft.Text(" non trovato"))
            self.pagee(self.testi)


        else:
            self.testi.append(ft.Text("  trovato, ecco i nodi:\n"))
            self.pagee(self.testi)
            for p in path:
                self.testi.append(ft.Text(p))
                self.pagee(self.testi)

    def pagee(self, testo):
        self._view._page.add(testo[0])
        self._view.update_page()
        testo.clear()


