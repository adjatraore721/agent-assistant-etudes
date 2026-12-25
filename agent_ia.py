from google import genai
from google.genai import types

client = genai.Client()

def consulter_cours(jour: str) -> str:
    """Donne le cours prévu pour un jour de la semaine, écrit en minuscules."""
    print("[Outil utilisé : cours]")
    cours = {"lundi": "Python à 8h", "mardi": "Statistiques à 10h", "mercredi": "Algorithmique à 14h"}
    return cours.get(jour, "Aucun cours ce jour-là")

def consulter_devoirs(jour: str) -> str:
    """Donne le devoir pour un jour de la semaine, écrit en minuscules."""
    print("[Outil utilisé : devoirs]")
    devoirs = {"lundi": "Exercice sur les listes", "mardi": "Calculer une moyenne", "mercredi": "Rédiger un résumé"}
    return devoirs.get(jour, "Aucun devoir ce jour-là")
def calculer_moyenne(notes: list[float]) -> str:
    """Calcule la moyenne d'une liste de notes."""
    print("[Outil utilisé : moyenne]")
    if not notes:
        return "Aucune note fournie."
    return str(sum(notes) / len(notes))

chat = client.chats.create(
    model="gemini-3.6-flash",
       config=types.GenerateContentConfig(
        system_instruction=(
            "Tu es l'assistant d'études d'une étudiante. "
            "Réponds en français, en une ou deux phrases. "
            "N'invente jamais un cours ni un devoir : utilise les outils. "
            "Refuse poliment les sujets sans rapport avec les études."
        ),
        tools=[consulter_cours, consulter_devoirs, calculer_moyenne],
    ),
)

while True:
    question = input("Votre question (ou 'stop') : ")
    if question.lower() == "stop":
        break
    try:
        reponse = chat.send_message(question)
        print(reponse.text)
    except Exception as erreur:
        print("Désolé, je n'arrive pas à répondre pour le moment.")
        print("Détail :", erreur)