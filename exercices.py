from fastapi import FastAPI, HTTPException

app = FastAPI()

livres = [
    {"id": 1, "titre": "L'Étranger", "auteur": "Camus", "prix": 12},
    {"id": 2, "titre": "Crime et Châtiment", "auteur": "Dostoïevski", "prix": 18},
    {"id": 3, "titre": "Les Misérables", "auteur": "Hugo", "prix": 20},
    {"id": 4, "titre": "Germinal", "auteur": "Zola", "prix": 8},
    {"id": 5, "titre": "Les Frères Karamazov", "auteur": "Dostoïevski", "prix": 25}
]

@app.get("/livres/{livre_id}")
def  recuperer_livre(livre_id: int):
    for livre in livres:
        if livre["id"] == livre_id:
            return livre
    raise HTTPException(
        status_code= 404,
        detail = "Livre introuvable"
    )
@app.get("/livres")
def filtrer_livre(prix_minimum: float | None = None, prix_maximum:float | None = None):
    liste_livres = []
    for livre in livres:
        if prix_minimum is not None:
            if livre["prix"] < prix_minimum:
                continue
        if prix_maximum is not None:
            if livre["prix"] > prix_maximum:
                continue

        liste_livres.append(livre)
        
    return liste_livres
    

produits = [
    {"id": 1, "nom": "Ordinateur", "categorie": "Informatique", "prix": 800, "stock": 5},
    {"id": 2, "nom": "Souris", "categorie": "Informatique", "prix": 25, "stock": 0},
    {"id": 3, "nom": "Téléphone", "categorie": "Téléphonie", "prix": 500, "stock": 10},
    {"id": 4, "nom": "Clavier", "categorie": "Informatique", "prix": 50, "stock": 8},
    {"id": 5, "nom": "Casque", "categorie": "Audio", "prix": 80, "stock": 0}
]



@app.get("/produits/{produit_id}")
def recuperer_produit(produit_id: int):
    for produit in produits:
        if produit["id"] == produit_id:
            return produit
    raise HTTPException(
        status_code= 404,
        detail= "Produit non disponible"
    )

@app.get("/produits")
def filtrer_produit(categorie: str | None = None, prix_max: float | None = None, disponible: bool | None = None):
    liste_produits = []

    for produit in produits:
      if categorie is not None:
          if produit["categorie"].lower() != categorie.lower():
              continue
      if prix_max is not None:
          if produit["prix"] > prix_max:
              continue
      if disponible is not None:
          est_disponible = produit["stock"] > 0

          if disponible != est_disponible:
              continue
      liste_produits.append(produit)
              
            
        
    return liste_produits
            
            
            