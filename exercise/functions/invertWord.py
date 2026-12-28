def invertWord(phrase):
    list_phrase = phrase.split(" ")
    list_phrase.reverse()
    return " ".join(list_phrase)    
## toma la frase la separa en palabras en una lista, invierte el orden de las palabras
#  y las vuelve a unir en una frase.