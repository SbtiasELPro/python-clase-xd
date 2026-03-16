meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Emoji Muerto de Risa",
            "DELULU": "Expectativas altas",
            "FACTO": "realmente real"
            }
print("Palabras Disponibles: ", meme_dict.keys())
word = input("Ingresa la palabra que quieres consultar").upper()

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("No tenemos disponible we esa palabra we we we ")
