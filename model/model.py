import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.lista_stazioni=DAO.get_all_stazioni()
        self.tratte=None

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # Prendo le tratte fino all'anno specificato
        self.tratte = DAO.get_tratte_fino_a(year)

        self.G.clear()

        # aggiungo gli archi usando gli oggetti Stazione (i nodi vengono creati in automatico)
        for (id1, id2) in self.tratte:
            self.G.add_edge(self.lista_stazioni[id1], self.lista_stazioni[id2])




    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return sorted(self.G.nodes, key=lambda s: s.id)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_recursive(start)
        return a


    def get_reachable_bfs_tree(self, start):
        # visita in ampiezza partendo da start
        tree = nx.bfs_tree(self.G, start)
        nodi = list(tree.nodes)
        if start in nodi:
            nodi.remove(start)
        return nodi

    def get_reachable_recursive(self, start):
        visitato = []
        # visita in profondità
        self._recursive_visit(start, visitato)
        # tolgo la stazione di partenza dall'elenco finale
        if start in visitato:
            visitato.remove(start)
        return visitato

    def _recursive_visit(self, nodo, visitato):
        # segno il nodo  visitato per evitare cicli infinit
        visitato.append(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitato:
                self._recursive_visit(vicino, visitato)



