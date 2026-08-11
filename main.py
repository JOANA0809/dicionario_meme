memes_atuais = {
            "67": "Um meme que não tem significado",
            "aura": "Ter aura é como ter reconhecimentopor algo, que voce fez",
            "beta": "Uma pessoa como certas dificuldades de compreender algo",
            "cringe": "Algo vergonhoso ou constrangedor",
            }

pergunta = input("qual palavra voc~e não conhece o sentido?").lower()

if pergunta in memes_atuais.keys():
    print(memes_atuais[pergunta])
else:
    print("Não conhecemos esse termo!!!")
