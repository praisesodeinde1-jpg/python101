from words import english, french, spanish

print("¡Bienvenido al Diccionario Tecnológico!")
print("*" * 60)
print(f"¡El Diccionario Tecnológico te ofrece {len(spanish.words)} términos tecnológicos gratis!")
print()
print("Para inglés presiona: 1\nPara francés presiona: 2\nPara español presiona: 3")
print("*" * 60)

language = input("Elige el idioma: ")

while True:
    if language == '1':
        word = input("Ingresa una palabra técnica en inglés: ").lower()
        if word in spanish.words:
            print(f"SIGNIFICADO DE {word.upper()}:")
            for n, i in enumerate(spanish.words[word], 1):
                print(f"{n}. {i}")
        else:
            print(f"{word} aún no está en el Diccionario Tecnológico. Elige otra palabra.")
            continue  
        another = input("¿Quieres buscar otra palabra? [s(SÍ), n(NO)]: ").lower()
        if another == 's':
            continue
        elif another == 'n':
            print("Adiós...")
            break
        else:
            print("Respuesta no válida. Saliendo de la aplicación...")

    elif language == '3':
        word = input("Ingresa una palabra técnica en francés: ").lower()
        if word in spanish.words:
            print(f"SIGNIFICADO DE {word.upper()}:")
            for n, i in enumerate(spanish.words[word], 1):
                print(f"{n}. {i}")
        else:
            print(f"{word} aún no está en el Diccionario Tecnológico. Elige otra palabra.")
            continue  
        another = input("¿Quieres buscar otra palabra? [s(SÍ), n(NO)]: ").lower()
        if another == 's':
            continue
        elif another == 'n':
            print("Adiós...")
            break
        else:
            print("Respuesta no válida. Saliendo de la aplicación...")

    elif language == '3':
        word = input("Ingresa una palabra técnica en español: ").lower()
        if word in spanish.words:
            print(f"SIGNIFICADO DE {word.upper()}:")
            for n, i in enumerate(spanish.words[word], 1):
                print(f"{n}. {i}")
        else:
            print(f"{word} aún no está en el Diccionario Tecnológico. Elige otra palabra.")
            continue  
        another = input("¿Quieres buscar otra palabra? [s(SÍ), n(NO)]: ").lower()
        if another == '1':
            continue
        elif another == '2':
            print("Adiós...")
            break
        else:
            print("Respuesta no válida. Saliendo de la aplicación...")

    else:
        print("El Diccionario Tecnológico no puede procesar esta solicitud. Intenta de nuevo con ('1', '2' o '3').")
        break
