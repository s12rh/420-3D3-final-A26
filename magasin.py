# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================
from composant import ComposantVentes

_ventes = []   # chaque vente : {"employe": str, "montant": float, "categorie": str}


def enregistrer_vente(employe_nom: str, montant: float, categorie: str) -> None:
    _ventes.append({"employe": employe_nom, "montant": montant, "categorie": categorie})


def total_par_categorie() -> dict:
    totaux = {}
    for v in _ventes:
        totaux[v["categorie"]] = totaux.get(v["categorie"], 0.0) + v["montant"]
    return totaux


def historique() -> list:
    return list(_ventes)


# ============================================================
# Employe
# ============================================================

class Employe(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def calculer_prix(self) -> float:
        return self.ventes_totales()

    def ventes_totales(self) -> float:
        total = 0.0
        for v in _ventes:
            if v["employe"] == self._nom:
                total += v["montant"]
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for v in _ventes:
            if v["employe"] == self._nom:
                count += 1
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")


# ============================================================
# Succursale
# ============================================================

class Succursale(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom
        self._employes = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, employe: Employe) -> None:
        self._employes.append(employe)

    def calculer_prix(self) -> float:
        return self.ventes_totales()

    def ventes_totales(self) -> float:
        total = 0.0
        for e in self._employes:
            total += e.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for e in self._employes:
            count += e.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._employes:
            e.afficher(indent + 1)


# ============================================================
# Region
# ============================================================

class Region(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom
        self._succursales = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter_succursale(self, succursale: Succursale) -> None:
        self._succursales.append(succursale)

    def ventes_totales(self) -> float:
        total = 0.0
        for s in self._succursales:
            total += s.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for s in self._succursales:
            count += s.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🗺️ Région : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for s in self._succursales:
            s.afficher(indent + 1)


# ============================================================
# Compagnie
# ============================================================

class Compagnie(ComposantVentes):
    def __init__(self, nom: str):
        self._nom = nom
        self._regions = []

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter_region(self, region: Region) -> None:
        self._regions.append(region)

    def ventes_totales(self) -> float:
        total = 0.0
        for r in self._regions:
            total += r.ventes_totales()
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for r in self._regions:
            count += r.nombre_transactions()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for r in self._regions:
            r.afficher(indent + 1)


# ============================================================
# Programme principal — pour tester
# ============================================================

# singleton

class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def enregistrer(employe_nom: str, montant: float, categorie: str) -> None:
        enregistrer_vente(employe_nom, montant, categorie)

    def total_par_categorie() -> dict:
        return total_par_categorie()

    def historique() -> list:
        return historique()
    
    def ventes_par_employe(employe_nom: str) -> float:
        total = 0.0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                total += v["montant"]
        return total

    def transactions_par_employe(employe_nom: str) -> int:
        count = 0
        for v in self._ventes:
            if v["employe"] == employe_nom:
                count += 1
        return count

if __name__ == "__main__":
    # Ventes
    enregistrer_vente("Alice", 59.99, "Jeux vidéo")
    enregistrer_vente("Alice", 24.50, "Cartes à collectionner")
    enregistrer_vente("Bob",   89.99, "Jeux vidéo")
    enregistrer_vente("Carol", 44.00, "Jeux de société")
    enregistrer_vente("Carol", 12.75, "Cartes à collectionner")

    # Employés
    alice = Employe("Alice")
    bob   = Employe("Bob")
    carol = Employe("Carol")

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter_employe(alice)
    montreal.ajouter_employe(bob)

    laval = Succursale("Laval")
    laval.ajouter_employe(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter_succursale(montreal)
    quebec.ajouter_succursale(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter_region(quebec)

    # Affichage
    gamezone.afficher()
    print()
    print(f"Ventes totales : {gamezone.ventes_totales():.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions()}")
    print(f"Totaux par catégorie : {total_par_categorie()}")
