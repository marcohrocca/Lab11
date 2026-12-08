import networkx as nx
from networkx.algorithms.components import number_connected_components
from networkx.algorithms.traversal import bfs_tree

from database.dao import DAO
from model.stazione import Stazione

#Import necessario per metodo iterativo
from collections import deque


class Model:
    def __init__(self):
        self._dao = DAO()
        self.G = nx.Graph()
        self._id_map = {}


    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """

        #Creo dizionario che ha come chiave id della stazione e come valore l'oggetto stazione
        stazioni=self._dao.get_stazioni()
        for stazione in stazioni:
            id_stazione=stazione.id
            self._id_map[id_stazione]=stazione

        #Resetto grafico
        self.G.clear()

        tratte_totali=self._dao.get_tratte()
        for tratta in tratte_totali:
            anno=tratta.anno
            if anno<=year: #La tratta è valida
                #allora aggiungo arco non pesato,tra le due stazioni
                #In cui oggetto viene ricavato grazie a dizionario self._id_map
                self.G.add_edge(self._id_map[tratta.id_stazione1],self._id_map[tratta.id_stazione2])
    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return sorted(list(self.G.nodes()))

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return number_connected_components(self.G)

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

        #Inizio provando funzione networkx,uso bfs,visto che dopo per metodo ricorsivo
        #verrà usata DFS
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        if a==b:
            return a
        else:
            print("Almeno uno dei due metodi non funziona,fai attenzione")
            return None



    def get_reachable_bfs_tree(self,start):
        albero=bfs_tree(self.G,start)
        lista=list(albero.nodes())
        lista.remove(start)
        return sorted(lista)

    def get_reachable_iterative(self,start):
        visitati=deque([start])
        da_visitare=deque([start])
        while da_visitare: #Finchè da visitare esiste ovvero non è vuota esegui il mio
                           # codice, se vuota fermati
            nodo = da_visitare.popleft() #Cancella primo elemento di una lista e lo salva
                                         # nella variabile
            vicini=self.G.neighbors(nodo) #lista dei vicini
            for vicino in vicini:
                if vicino not in visitati:
                    #print(vicino)
                    da_visitare.append(vicino)
                    visitati.append(vicino)

        visitati.remove(start)
        return sorted(visitati)



