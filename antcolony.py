import flet as ft
import random 
import math

class AntColony:

    def __init__(self, distances, n_ants,n_best, n_iterations, decay, alpha=1, beta=2)
        self.distances = distances
        self.n_ants = n_ants
        self.n_iterations = n_iterations
        self.decay = decay
        self.alpha = alpha
        self.beta = beta
        n = len(distances)
        self.pheromones = [[1.0 for _ in range(n)] for _ in range(n)]
            
        # Variables pour le meilleur chemin trouvé
        self.meilleur_chemin = None
        self.meilleure_distance = float('inf')
            
        # Toutes les indices de villes
        self.all_indices = range(n)

        # Variables pour stocker le meilleur chemin et la meilleure distance
        self.meilleur_chemin = None
        self.meilleure_distance = float('inf')

    def run(self, callback_maj, evenement_arret):
        pass
        

    def calculer_distance_chemin(self, chemin):
        long=0
        for i in range(len(chemin) - 1):
            total += self.distances[chemin[i]][chemin[i+1]]
        return long
        pass

    
    
    def generer_chemin_fourmi(self):
        #ville aléatoire
        chemin = [random.randint(0, len(self.distances) - 1)]
        
        #autres villes
        while len(chemin) < len(self.distances):
            prochaines_probas = self.calculer_probabilites_mouvement(chemin)
            prochaine_ville = self.choisir_prochaine_ville(prochaines_probas)
            chemin.append(prochaine_ville)
        
        return (chemin, self.calculer_distance_chemin(chemin))

    def calculer_probabilites_mouvement(self, chemin):
        
        ville_actuelle = chemin[-1]
        probabilites = []
        
        for ville in self.all_indices:
            if ville in chemin:
                probabilites.append(0)  
            else:
                pheromone = self.pheromones[ville_actuelle][ville] ** self.alpha
                heuristique = (1.0 / self.distances[ville_actuelle][ville]) ** self.beta
                probabilites.append(pheromone * heuristique)
        total = sum(probabilites)
        if total > 0:
            return [p / total for p in probabilites]
        else:
            return [0] * len(probabilites)
    
    def choisir_ville_suivante(self, probabilites):
        r = random.random()
        cumul = 0
        
        for i, p in enumerate(probabilites):
            cumul += p
            if cumul >= r:
                return i
        
        return len(probabilites) - 1
    
    def deposer_pheromones(self, tous_chemins):
        chemins_tries = sorted(tous_les_chemins, key=lambda x: x[1])
        for chemin, distance in chemins_tries[:self.n_best]:
            for i in range(len(chemin) - 1):
                ville1, ville2 = chemin[i], chemin[i+1]
                self.pheromones[ville1][ville2] += 1.0 / distance

if __name__ == "__main__":
    distances = [
        [0, 2, 9, 10],
        [1, 0, 6, 4],
        [15, 7, 0, 8],
        [6, 3, 12, 0]
    ]
    # Créer une instance de la colonie de fourmis
    colonie_fourmis = AntColony(distances, n_fourmis=3, n_meilleurs=5, n_iterations=100, decroissance=0.95, alpha=1, beta=2)