"""Générateur aléatoire d'excuses."""

import random

QUI = [
    "Mon chat",
    "Le bus",
    "Un voisin",
    "Mon petit frère",
    "Un pigeon",
    "Mon réveil",
    "Une mise à jour Windows",
    "Un écureuil",
]

ACTION = [
    "a mangé",
    "a caché",
    "a supprimé",
    "a volé",
    "a cassé",
    "a bloqué",
    "a fait disparaître",
    "a renversé du café sur",
]

QUOI = [
    "mon ordinateur",
    "mes clés",
    "mon TD",
    "mon chargeur",
    "mon sac à dos",
    "mon code source",
    "mes notes de cours",
    "ma connexion Internet",
]


def generer_excuse() -> str:
    """Génère et retourne une excuse aléatoire composée de 3 éléments."""
    sujet = random.choice(QUI)
    verbe = random.choice(ACTION)
    objet = random.choice(QUOI)
    return f"{sujet} {verbe} {objet}."


if __name__ == "__main__":
    print(generer_excuse())
