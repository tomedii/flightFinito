import networkx as nx
from networkx.classes import neighbors

from database.dao import DAO
graph = nx.Graph

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._airports = DAO.getAllAirports()
        self._idMapAirports = {}
        for a in self._airports:
            self._idMapAirports[a.ID] = a

    def buildGraph(self, nMin):
        nodes = DAO.getAllNodes(nMin, self._idMapAirports)
        self._graph.add_nodes_from(nodes)
        edgess = self.addAllEdges()
        print(len(nodes), edgess)



        #print("n nodi ", len(self._graph.nodes), "\n n archi ", self._graph.number_of_edges())

    def addAllEdges(self):
        allEdges =  DAO.getAllEdges(self._idMapAirports)
        for e in allEdges:
            #devo controllare che i nodi siano nel grafo
            if e.aeroportoP in self._graph and e.aeroportoA in self._graph:
                #devo controllare anche se l'arco esiste e quindi aggiungo il peso o lo creo
                if self._graph.has_edge(e.aeroportoP, e.aeroportoA):
                    self._graph[e.aeroportoP][e.aeroportoA]["weight"] += e.peso
                else:
                    self._graph.add_edge(e.aeroportoP, e.aeroportoA, weight=e.peso)
        return self._graph.number_of_edges()

    def getGraphDetails(self):
        return self._graph.number_of_nodes(), self._graph.number_of_edges()

    def getAllNodes(self):
        nodes = list(self._graph.nodes)
        nodes.sort(key=lambda x: x.IATA_CODE)
        return nodes

    def getSortedNeighbors(self, node):
        neighbors = self._graph.neighbors(node)
        tuplaN = []
        for n in neighbors:
            tuplaN.append((n, self._graph[node][n]["weight"]))
        tuplaN.sort(key=lambda x: x[1], reverse=True)
        return tuplaN

    def getPath(self, v0, v1):
        #se metto None ignora gli archi e mi trova il cammino minimo
        path = nx.dijkstra_path(self._graph, v0, v1, weight=None)
        path2 = nx.shortest_path(self._graph, v0, v1, weight=None)
        print(path)
        return path


