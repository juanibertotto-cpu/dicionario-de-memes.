meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "DELULU": "Una persona con expectativas altas",
            "CREEPY": "Algo que da miedo",
            "GAGA": "Alguien que esta senil",
            "AGGRO": "Ponerse agresivo/enojado"
            }
print("Palabras disponibles:",meme_dict.keys())
word = input("Ingresa la palabra que quieres ver").upper()

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Perdón,no tenemos esa palabra")
