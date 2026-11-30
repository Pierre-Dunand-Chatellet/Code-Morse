<img src="logo.svg" width="96" alt="Logo : un point et un tiret">

# Code Morse

![Aperçu du projet](apercu.png)

J'ai rangé l'alphabet Morse dans un arbre binaire, puis je m'en sers pour coder
et décoder des messages et pour les faire entendre. C'est un TP de Terminale NSI,
« Arbre binaire et code Morse », fait pendant le chapitre sur les arbres.

## Comment ça marche

Chaque lettre est un nœud de l'arbre. Depuis un nœud, un **trait** (`-`) mène au
fils **gauche** et un **point** (`.`) au fils **droit**. La racine ne porte aucune
lettre. Le code d'une lettre, c'est donc le chemin pour aller de la racine jusqu'à
elle :

```
                    (racine)
            -  /                \  .
             T                    E
          -/   \.              -/   \.
          M     N              A     I
         / \   / \            / \   / \
        O   G K   D          W   R U   S
```

`S` est à droite, droite, droite : son code est `...`. `O` est à gauche, gauche,
gauche : `---`.

- `inserer(racine, code, lettre)` suit le code signe par signe et crée les nœuds
  qui manquent, puis pose la lettre au bout.
- `construire_arbre()` insère les 26 lettres du dictionnaire `CODE`.
- `decoder(racine, code)` suit le chemin donné par le code. C'est rapide : au
  plus 4 pas pour une lettre.
- `coder(racine, lettre)` fait l'inverse, et c'est plus dur : on ne sait pas où
  est la lettre. La fonction est récursive : elle cherche dans le sous-arbre
  gauche (en ajoutant un `-` devant), puis dans le droit (en ajoutant un `.`),
  et renvoie `None` si la lettre n'y est pas.
- `encoder_message` et `decoder_message` font la même chose pour une phrase :
  une espace entre les lettres, un `/` entre les mots.
- Le bruiteur (`jouer_message`) respecte les durées du Morse : un point dure 1
  unité, un trait 3, il y a 3 unités entre deux lettres et 7 entre deux mots.
  Le son n'est plus le bip sec de `winsound.Beep` : `son_doux` joue une onde
  sinusoïdale de 600 Hz, moins forte, avec un court fondu au début et à la fin.

## Mode d'emploi

- **Message** : écrivez des lettres (`Hello World`) ou du Morse
  (`.... . .-.. .-.. --- / .-- --- .-. .-.. -..`).
- **Coder** (ou la touche Entrée) traduit les lettres en Morse.
- **Décoder** traduit le Morse en lettres.
- **Écouter** fait entendre le message. Pendant l'écoute, le chemin de la lettre
  jouée s'allume en rouge dans l'arbre.
- Après Coder ou Décoder, les lettres du message s'allument en jaune dans l'arbre.
- Les erreurs s'affichent en rouge sous le résultat : accents et chiffres (ils
  n'ont pas de code ici), code Morse inconnu (`......`), message vide.

## Captures

| Coder « Hello World » | Une erreur | Au lancement |
| --- | --- | --- |
| ![Coder](captures/coder.png) | ![Erreur](captures/erreur.png) | ![Au lancement](captures/depart.png) |

## Ce que j'ai appris

Le plus dur a été `coder`. Pour décoder, le code dit exactement où aller. Pour
coder, il faut fouiller tout l'arbre : la fonction récursive construit le chemin
en ajoutant un signe devant le résultat de l'appel sur le fils, et renvoie
`None` pour dire « la lettre n'est pas dans ce sous-arbre ».

## Qui a écrit quoi

Le squelette vient du TP. Les fonctions des exercices (`Noeud`, `inserer`,
`construire_arbre`, `decoder`, `coder`, les messages et le bruiteur) sont de moi.
L'interface graphique (classe `AppliMorse` et ce qui la précède) et le son doux
(`son_doux`) ont été écrits par une IA (Claude), en appelant mes fonctions. Le
logo (un point et un tiret, avec C et M écrits en Morse dedans) est dessiné par
moi et mis en SVG par l'IA ; `icone.png` en est la version pour la fenêtre.

## Lancer

```bash
python "code morse.py"
```

Tkinter est fourni avec Python. Garder `icone.png` à côté du programme pour
l'icône de la fenêtre. Windows seulement : le son passe par `winsound`
et l'interface utilise la police Bahnschrift.

---

Pierre Dunand-Chatellet — [tous mes projets](https://dunandchatellet.fr/projets.html)
