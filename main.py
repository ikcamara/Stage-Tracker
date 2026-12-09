from fastapi import FastAPI,HTTPException

app = FastAPI()

@app.get("/")
def accueil():
    return {"message": "Bienvenue sur Stage Tracker"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/info")
def info():
    return {
        "nom": "Stage Tracker",
        "version": "1.0.0",
        "description": "Application de gestion et de suivi de candidatures"
    }

candidatures_db =[
    {
    "id" : 1,
    "nom_entreprise": "Kagny Technologie",
    "poste": "Administrateur Reseau",
    "ville": "Conakry",
    "statut": "En attente",
    "priorite": "Basse"
},
    {
    "id" : 2,
    "nom_entreprise": "Orange",
    "poste": "Developpement web",
    "ville": "Angers",
    "statut": "En attente",
    "priorite": "Haute"
},
    {
    "id" : 3,
    "nom_entreprise": "Google",
    "poste": "Integration IA",
    "ville": "Paris",
    "statut": "En attente",
    "priorite": "Haute"
},
    {
    "id" : 4,
    "nom_entreprise": "MTN",
    "poste": "Administrateur System",
    "ville": "Conakry",
    "statut": "En attente",
    "priorite": "Basse"
},
    {
    "id" : 5,
    "nom_entreprise": "Gemini",
    "poste": "Developpeur Frontend",
    "ville": "Dallas",
    "statut": "Entretien",
    "priorite": "Haute"
}
] 

@app.get("/candidatures")
def recuperer_candidatures(ville: str | None = None, statut: str | None = None, priorite: str | None = None, entreprise: str | None = None):
    liste_candidatures= []
    for candidature in candidatures_db:
       if ville is not None:
           if candidature["ville"].lower() != ville.lower():
               continue
       if statut is not None:
           if candidature["statut"].lower() != statut.lower():
               continue
       if priorite is not None:
                  if candidature["priorite"].lower() != priorite.lower():
                      continue
       if entreprise is not None:
                   if entreprise.lower() not in candidature["nom_entreprise"].lower():
                       continue
       liste_candidatures.append(candidature)

    return liste_candidatures
   
@app.get("/candidatures/total")
def total_candidatures():
    total = 0
    for candidature in candidatures_db:
        total+=1

    return total

@app.get("/candidatures/en_attente")
def candidature_en_attente():
    en_attente = []
    for candidature in candidatures_db:
        if candidature["statut"] == "En attente":
            en_attente.append(candidature)
    return en_attente
@app.get("/candidatures/entretiens")
def entretiens():
    entretiens = []
    for candidature in candidatures_db:
        
        if candidature["statut"] == "Entretien":
            entretiens.append(candidature)
    return entretiens
@app.get("/candidatures/acceptees")
def candidatures_acceptees():
    acceptees = []
    for candidature in candidatures_db:
        if candidature["statut"] == "Acceptée":
            acceptees.append(candidature)
    return acceptees
@app.get("/candidatures/refusees")
def candidatures_refusees():
    refusees = []
    for candidature in candidatures_db:
        if candidature["statut"] == "Refusée":
            refusees.append(candidature)
    return refusees

@app.get("/candidatures/statistiques")
def stats():
    return {
        "message" : "Statistiques",
        "total": total_candidatures(),
        "en_attente": len(candidature_en_attente()),
        "acceptees" : len(candidatures_acceptees()),
        "refusees" : len(candidatures_refusees()),
        "entretiens" : len(entretiens()) 
    }

@app.get("/candidatures/{candidature_id}")
def consulter_candidatures(candidature_id: int):
    for candidature in candidatures_db:
        if candidature_id == candidature["id"]:
            return candidature

    raise HTTPException(
        status_code= 404,
        detail = "Candidature introuvable"
    )