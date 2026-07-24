Snake ia
Description

Automatic snake game with machine learning. Classic snake game with basics rules.
The first attempt was aleatory for the model to learn then it become autonomous.

Technologies utilisées

    Python
    Pytorch
    Pygame
    Matplotlib
    

Fonctionnement

    The proramme open on a window of the game snake who first have some aleatory move. 
    After every move, the state of the snake, the reward for the LM, the score, if the game is done or not are save. 
    When a new record happen the current model state is save in a file.

    The reward are +10 for the snake eaten the apple, 
    - 10 when it die,
    + the distance between the snake and the apple.

    Also an other window is open for the plot with the number of games, the scores, ande the mean scores.

Exemple photo of the model:

<img width="588" height="464" alt="Screenshot From 2026-07-22 14-59-56" src="https://github.com/user-attachments/assets/226b84db-0784-4b30-886b-b0c3d6cd960a" />


Améliorations possibles

    Change some aspcect from the model, add more complexification
    Add variaton in epsilon and gamma
    Remplacer MyMemory par une API plus performante (DeepL, Google Translate ou LibreTranslate).
    Ajouter la prononciation et la détection automatique de la langue.
