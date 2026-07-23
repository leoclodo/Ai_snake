Snake ia
Description

Automatic snake game with machine learning. Classic snake game with basics rules.
The first attempt was aleatory for the model to learn then it become autonomous.

Technologies utilisées

    Python
    Pytorch
    

Fonctionnement

    L'utilisateur saisit une phrase et choisit les langues d'entrée et de sortie.
    La phrase est normalisée puis découpée en mots grâce à NLTK.
    Chaque mot est recherché dans le dictionnaire JSON.
    Si le mot existe, sa traduction est utilisée directement.
    Sinon, une requête est envoyée à l'API MyMemory.
    La traduction récupérée est ajoutée au dictionnaire JSON.
    Les mots traduits sont assemblés pour reconstruire la phrase finale.

Améliorations possibles

    Ajouter davantage de langues.
    Gérer les expressions complètes plutôt que les mots isolés.
    Améliorer la gestion de la ponctuation et de la conjugaison.
    Mettre en place des tests unitaires.
    Remplacer MyMemory par une API plus performante (DeepL, Google Translate ou LibreTranslate).
    Ajouter la prononciation et la détection automatique de la langue.
