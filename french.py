from words import english, french, spanish

print("Bienvenue dans le Dictionnaire Tech !")
print("*" * 60)
print(f"Le Dictionnaire Tech vous offre {len(french.words)} termes technologiques gratuitement !")
print()
print("Pour l'anglais, appuyez sur : 1\nPour le français, appuyez sur : 2\nPour l'espagnol, appuyez sur : 3")
print("*" * 60)

language = input("Choisissez une langue : ")

while True:
    if language == '1':
        word = input("Entrez un mot technique anglais : ").lower()
        if word in french.words:
            print(f"SIGNIFICATION DE {word.upper()} :")
            for n, i in enumerate(french.words[word], 1):
                print(f"{n}. {i}")
        else:
            print(f"{word} n'est pas encore dans le Dictionnaire Tech. Choisissez un autre mot.")
            continue
        another = input("Voulez-vous rechercher un autre mot ? [o(OUI), n(NON)] : ").lower()
        if another == 'o':
            continue
        elif another == 'n':
            print("Au revoir...")
            break
        else:
            print("Réponse invalide. Fermeture de l'application...")

    elif language == '2':
        word = input("Entrez un mot technique français : ").lower()
        if word in french.words:
            print(f"SIGNIFICATION DE {word.upper()} :")
            for n, i in enumerate(french.words[word], 1):
                print(f"{n}. {i}")
        else:
            print(f"{word} n'est pas encore dans le Dictionnaire Tech. Choisissez un autre mot.")
            continue
        another = input("Voulez-vous rechercher un autre mot ? [o(OUI), n(NON)] : ").lower()
        if another == 'o':
            continue
        elif another == 'n':
            print("Au revoir...")
            break
        else:
            print("Réponse invalide. Fermeture de l'application...")

    elif language == '2':
        word = input("Entrez un mot technique espagnol : ").lower()
        if word in french.words:
            print(f"SIGNIFICATION DE {word.upper()} :")
            for n, i in enumerate(french.words[word], 1):
                print(f"{n}. {i}")
        else:
            print(f"{word} n'est pas encore dans le Dictionnaire Tech. Choisissez un autre mot.")
            continue
        another = input("Voulez-vous rechercher un autre mot ? [o(OUI), n(NON)] : ").lower()
        if another == '1':
            continue
        elif another == '3':
            print("Au revoir...")
            break
        else:
            print("Réponse invalide. Fermeture de l'application...")

    else:
        print("Le Dictionnaire Tech ne peut pas traiter cette demande. Réessayez avec ('1', '2' ou '3').")
        break
