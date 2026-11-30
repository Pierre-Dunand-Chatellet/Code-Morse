# Code Morse

![Aperçu du projet](apercu.png)

TP de Terminale NSI : le code Morse rangé dans un arbre binaire. Depuis un nœud,
un trait (`-`) mène au fils gauche et un point (`.`) au fils droit ; la racine ne
porte aucune lettre.

La fenêtre code un message en Morse, décode du Morse en lettres et fait entendre
le message. L'arbre est dessiné à partir du vrai arbre `Noeud` : les lettres du
message s'allument en jaune, et pendant l'écoute le chemin de la lettre jouée
passe en rouge.

**Qui a écrit quoi :** le squelette vient du TP. Les fonctions des exercices
(`Noeud`, `inserer`, `construire_arbre`, `decoder`, `coder`, les messages et le
bruiteur) sont de moi. L'interface graphique (classe `AppliMorse` et ce qui la
précède) a été écrite par une IA (Claude), en appelant mes fonctions.

## Lancer

```bash
python "code morse.py"
```

Tkinter est fourni avec Python. Windows seulement : le son passe par `winsound`
et l'interface utilise la police Bahnschrift.

---

Pierre Dunand-Chatellet — [tous mes projets](https://dunandchatellet.fr/projets.html)
