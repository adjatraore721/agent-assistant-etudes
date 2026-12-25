cours = {"lundi": "Python à 8h", "mardi": "Statistiques à 10h",
         "mercredi": "Algorithmique à 14h"}
devoirs = {"lundi": "Exercice sur les listes", "mardi": "Calculer une moyenne", "mercredi": "Rédiger un résumé"}

def chercher(donnees, question):
    for jour in donnees:
        if jour in question:
            return donnees[jour]
    return "Aucune information pour ce jour."

while True:
    question = input("Votre question (ou 'stop') : ").lower()
    if question == "stop":
        break
    if "devoir" in question:
        print(chercher(devoirs, question))
    elif "cours" in question:
        print(chercher(cours, question))
    else:
        print("Parlez-moi de vos cours ou de vos devoirs.")