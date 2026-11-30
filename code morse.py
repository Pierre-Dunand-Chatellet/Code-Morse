"""Squelette du TP « Arbre binaire et code Morse » (Terminale NSI).

Convention : depuis un nœud, un TRAIT (-) mène au fils GAUCHE,
un POINT (.) mène au fils DROIT. La racine ne porte aucune lettre.
"""

import functools
import io
import math
import os
import struct
import threading
import time
import tkinter as tk
import wave
import winsound                  # module Windows, inclus dans Python

CODE = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',
    'E': '.',     'F': '..-.',  'G': '--.',   'H': '....',
    'I': '..',    'J': '.---',  'K': '-.-',   'L': '.-..',
    'M': '--',    'N': '-.',    'O': '---',   'P': '.--.',
    'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',
    'Y': '-.--',  'Z': '--..',
}


# --- Exercice 2 : la classe Noeud ------------------------------------------

class Noeud:

    def __init__(self):
        self.lettre = None
        self.gauche = None
        self.droite = None


# --- Exercice 3 : insertion ------------------------------------------------

def inserer(racine, code, lettre):
    noeud = racine
    for signe in code:
        if signe == '-':
            if noeud.gauche is None:
                noeud.gauche = Noeud()
            noeud = noeud.gauche
        elif signe == '.':
            if noeud.droite is None:
                noeud.droite = Noeud()
            noeud = noeud.droite
        else:
            raise ValueError("signe morse inconnu : " + signe)
    noeud.lettre = lettre


# --- Exercice 4 : construction de l'arbre ----------------------------------

def construire_arbre():
    racine = Noeud()
    for lettre, code in CODE.items():
        inserer(racine, code, lettre)
    return racine


# --- Exercice 5 : décoder un code Morse ------------------------------------

def decoder(racine, code):
    noeud = racine
    for signe in code:
        if signe == '-':
            noeud = noeud.gauche
        elif signe == '.':
            noeud = noeud.droite
        else:
            return None
        if noeud is None:
            return None
    return noeud.lettre


# --- Exercice 6 : coder une lettre -----------------------------------------

def coder(racine, lettre):
    if racine is None:
        return None
    if racine.lettre == lettre:
        return ''
    sous_gauche = coder(racine.gauche, lettre)
    if sous_gauche is not None:
        return '-' + sous_gauche
    sous_droite = coder(racine.droite, lettre)
    if sous_droite is not None:
        return '.' + sous_droite
    return None


# --- Exercice 7 : messages -------------------------------------------------

def encoder_message(arbre, texte):
    morse = []
    for mot in texte.upper().split():
        code_mot = []
        for lettre in mot:
            code_mot.append(coder(arbre, lettre))
        morse.append(' '.join(code_mot))
    return ' / '.join(morse)


def decoder_message(arbre, morse):
    texte = []
    for code_mot in morse.split('/'):
        lettres = []
        for code_lettre in code_mot.split():
            lettres.append(decoder(arbre, code_lettre))
        texte.append(''.join(lettres))
    return ' '.join(texte)


# --- Exercice 8 : le bruiteur (poste Windows) ------------------------------

FREQUENCE = 600                  # hertz
UNITE = 100                      # millisecondes par unité de temps
VOLUME = 0.35                    # de 0 à 1


@functools.lru_cache(maxsize=None)
def onde(frequence, duree):
    """Son WAV d'une sinusoïde, avec 8 ms de fondu au début et à la fin pour éviter le claquement."""
    taux = 44100
    n = int(taux * duree / 1000)
    fondu = int(taux * 0.008)
    echantillons = bytearray()
    for i in range(n):
        enveloppe = min(1, i / fondu, (n - i) / fondu)
        valeur = math.sin(2 * math.pi * frequence * i / taux)
        echantillons += struct.pack("<h", int(32767 * VOLUME * enveloppe * valeur))
    tampon = io.BytesIO()
    with wave.open(tampon, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(taux)
        w.writeframes(bytes(echantillons))
    return tampon.getvalue()


def son_doux(frequence, duree):
    """Remplace winsound.Beep, trop fort et trop sec : joue la note jusqu'au bout."""
    winsound.PlaySound(onde(frequence, duree), winsound.SND_MEMORY)


def jouer_signe(signe):
    """Émet un point (1 u) ou un trait (3 u), puis 1 u de silence."""
    if signe == '.':
        duree = 1 * UNITE
    elif signe == '-':
        duree = 3 * UNITE
    else:
        raise ValueError("signe inattendu : " + signe)
    son_doux(FREQUENCE, duree)
    time.sleep(UNITE / 1000)


def jouer_lettre(code):
    """Émet le code d'une lettre, signe après signe."""
    for signe in code:
        jouer_signe(signe)


def jouer_message(arbre, texte):
    """Émet tout le message : 3 u entre lettres, 7 u entre mots."""
    for i, mot in enumerate(texte.upper().split()):
        if i > 0:
            time.sleep(7 * UNITE / 1000)
        for j, lettre in enumerate(mot):
            if j > 0:
                time.sleep(3 * UNITE / 1000)
            code = coder(arbre, lettre)
            if code is not None:
                jouer_lettre(code)


# --- Interface graphique ----------------------------------------------------

FOND, NOIR, BLANC, DOUX = "#eceff3", "#111111", "#ffffff", "#444a55"
BLEU, ROUGE, JAUNE, ROUGE_TEXTE = "#1f6feb", "#c62a21", "#f5c400", "#b3261e"
TITRE = ("Bahnschrift", 26, "bold")
CORPS = ("Bahnschrift", 12)
GRAS = ("Bahnschrift", 12, "bold")
SIGNES = ("Cascadia Mono", 15)    # chasse fixe : chaque point et chaque trait reste distinct


def mettre_icone(fenetre):
    """Icône de la fenêtre : icone.png à côté du programme, ignorée si elle manque."""
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icone.png")
    if os.path.exists(chemin):
        fenetre.icone = tk.PhotoImage(file=chemin)      # garder une référence, sinon l'image disparaît
        fenetre.iconphoto(True, fenetre.icone)


def rectangle_arrondi(canvas, x1, y1, x2, y2, r, **options):
    points = [x1+r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y2-r, x2, y2,
              x2-r, y2, x1+r, y2, x1, y2, x1, y2-r, x1, y1+r, x1, y1]
    return canvas.create_polygon(points, smooth=True, **options)


class Bouton(tk.Canvas):
    """Bouton dessiné : ombre pleine, s'enfonce au clic, marche au clavier."""

    def __init__(self, parent, texte, commande, plein=False, largeur=130):
        super().__init__(parent, width=largeur + 6, height=50, bg=parent["bg"],
                         highlightthickness=0, takefocus=1, cursor="hand2")
        self.texte, self.commande, self.plein, self.largeur = texte, commande, plein, largeur
        self.enfonce = self.a_le_focus = False
        self.actif = True
        self.bind("<ButtonPress-1>", lambda e: self.enfoncer(True))
        self.bind("<ButtonRelease-1>", self.relacher)
        self.bind("<Return>", lambda e: self.invoquer())
        self.bind("<space>", lambda e: self.invoquer())
        self.bind("<FocusIn>", lambda e: self.marquer_focus(True))
        self.bind("<FocusOut>", lambda e: self.marquer_focus(False))
        self.dessiner()

    def dessiner(self):
        self.delete("all")
        l, d = self.largeur, (4 if self.enfonce else 0)
        if not self.enfonce:
            rectangle_arrondi(self, 6, 6, l + 4, 48, 10, fill=NOIR)
        fond = (NOIR if self.plein else BLANC) if self.actif else "#c9ced6"
        rectangle_arrondi(self, 2 + d, 2 + d, l + d, 44 + d, 10, fill=fond,
                          outline=BLEU if self.a_le_focus else NOIR, width=3)
        self.create_text(l / 2 + 1 + d, 23 + d, text=self.texte, font=GRAS,
                         fill=BLANC if self.plein and self.actif else NOIR)

    def enfoncer(self, etat):
        if self.actif:
            self.enfonce = etat
            self.dessiner()

    def relacher(self, event):
        if self.enfonce:
            self.enfoncer(False)
            if 0 <= event.x <= self.largeur + 6 and 0 <= event.y <= 50:
                self.commande()

    def marquer_focus(self, etat):
        self.a_le_focus = etat
        self.dessiner()

    def invoquer(self):
        if self.actif:
            self.commande()

    def activer(self, etat):
        self.actif = etat
        self.config(cursor="hand2" if etat else "arrow")
        self.dessiner()


def champ(parent, police, **options):
    return tk.Entry(parent, font=police, relief="flat", bd=8, bg=BLANC, fg=NOIR,
                    highlightthickness=3, highlightbackground=NOIR, highlightcolor=BLEU,
                    insertbackground=NOIR, selectbackground=JAUNE, selectforeground=NOIR,
                    **options)


class AppliMorse:

    def __init__(self, arbre):
        self.arbre = arbre
        self.lettres = set()          # lettres du dernier message, en jaune
        self.en_cours = None          # code joué par le fil du son, en rouge
        self.dessine = None
        self.joue = False
        f = self.fenetre = tk.Tk()
        f.title("Code Morse")
        mettre_icone(f)
        f.configure(bg=FOND, padx=28, pady=20)
        f.resizable(False, False)

        tk.Label(f, text="Code Morse", font=TITRE, bg=FOND, fg=NOIR).pack(anchor="w")
        tk.Label(f, text="Message en lettres, ou code en . et - (mots séparés par /)",
                 font=CORPS, bg=FOND, fg=DOUX).pack(anchor="w", pady=(6, 4))
        self.message = champ(f, SIGNES)
        self.message.pack(fill="x")
        self.message.insert(0, "SOS")
        self.message.bind("<Return>", lambda e: self.bouton_coder())

        ligne = tk.Frame(f, bg=FOND)
        ligne.pack(anchor="w", pady=(14, 0))
        Bouton(ligne, "Coder", self.bouton_coder, plein=True).pack(side="left", padx=(0, 10))
        Bouton(ligne, "Décoder", self.bouton_decoder).pack(side="left", padx=(0, 10))
        self.ecouter = Bouton(ligne, "Écouter", self.bouton_ecouter)
        self.ecouter.pack(side="left")

        tk.Label(f, text="Résultat", font=CORPS, bg=FOND, fg=DOUX).pack(anchor="w", pady=(10, 4))
        self.resultat = champ(f, SIGNES + ("bold",), state="readonly",
                              readonlybackground=BLANC)
        self.resultat.pack(fill="x")
        self.info = tk.Label(f, text="", font=CORPS, bg=FOND, fg=ROUGE_TEXTE)
        self.info.pack(anchor="w", pady=(4, 6))

        self.dessin = tk.Canvas(f, width=560, height=312, bg=BLANC,
                                highlightthickness=3, highlightbackground=NOIR)
        self.dessin.pack()
        self.dessiner_arbre()
        self.surveiller()

    def afficher(self, texte, erreur=""):
        self.resultat.config(state="normal")
        self.resultat.delete(0, "end")
        self.resultat.insert(0, texte)
        self.resultat.config(state="readonly")
        self.info.config(text=erreur)
        if erreur:
            self.lettres = set()
            self.dessiner_arbre()

    def lire_message(self):
        """(est_du_morse, mots) avec mots = liste de listes de codes ; None si invalide."""
        texte = self.message.get().upper()
        est_morse = texte.strip() != "" and set(texte) <= set(".-/ ")
        if est_morse:
            mots = [mot.split() for mot in texte.split("/")]
            inconnus = [c for mot in mots for c in mot if decoder(self.arbre, c) is None]
            if inconnus:
                self.afficher("", "Code inconnu : " + "   ".join(inconnus))
                return None
        else:
            inconnus = sorted(set(texte) - set(CODE) - {" "})
            if inconnus:
                self.afficher("", "Sans code Morse : " + " ".join(inconnus) + " (lettres sans accent seulement)")
                return None
            mots = [[coder(self.arbre, lettre) for lettre in mot] for mot in texte.split()]
        if not any(mots):
            self.afficher("", "Écrivez d'abord un message.")
            return None
        self.info.config(text="")
        self.lettres = {decoder(self.arbre, c) for mot in mots for c in mot}
        self.dessiner_arbre()
        return est_morse, mots

    def bouton_coder(self):
        lu = self.lire_message()
        if lu is None:
            return
        if lu[0]:
            self.afficher("", "C'est déjà du Morse : utilisez Décoder.")
        else:
            self.afficher(encoder_message(self.arbre, self.message.get()))

    def bouton_decoder(self):
        lu = self.lire_message()
        if lu is None:
            return
        if lu[0]:
            self.afficher(decoder_message(self.arbre, self.message.get()))
        else:
            self.afficher("", "Écrivez du Morse (. et -) pour décoder.")

    def bouton_ecouter(self):
        lu = self.lire_message()
        if lu is None or self.joue:
            return
        self.joue = True
        self.ecouter.activer(False)
        threading.Thread(target=self.jouer, args=(lu[1],), daemon=True).start()

    def jouer(self, mots):
        """Même rythme que jouer_message ; tourne à part pour ne pas figer la fenêtre."""
        for i, mot in enumerate(mots):
            if i > 0:
                time.sleep(7 * UNITE / 1000)
            for j, code in enumerate(mot):
                if j > 0:
                    time.sleep(3 * UNITE / 1000)
                self.en_cours = code
                jouer_lettre(code)
        self.en_cours = None
        self.joue = False

    def surveiller(self):
        if self.en_cours != self.dessine:
            self.dessine = self.en_cours
            self.dessiner_arbre()
        if not self.joue and not self.ecouter.actif:
            self.ecouter.activer(True)
        self.fenetre.after(30, self.surveiller)

    def dessiner_arbre(self):
        c = self.dessin
        c.delete("all")
        c.create_text(16, 14, text="← trait  –", anchor="nw", font=CORPS, fill=DOUX)
        c.create_text(548, 14, text="point  · →", anchor="ne", font=CORPS, fill=DOUX)
        code_rouge = self.en_cours or ""
        chemin = {code_rouge[:i] for i in range(1, len(code_rouge) + 1)}
        noeuds = []

        def parcourir(noeud, code, x, y, dx):
            for fils, signe, sens in ((noeud.gauche, "-", -1), (noeud.droite, ".", 1)):
                if fils is not None:
                    sur = code + signe in chemin
                    c.create_line(x, y, x + sens * dx, y + 64, width=4 if sur else 1,
                                  fill=ROUGE if sur else NOIR)
                    parcourir(fils, code + signe, x + sens * dx, y + 64, dx / 2)
            noeuds.append((noeud, code, x, y))

        parcourir(self.arbre, "", 280, 34, 136)
        for noeud, code, x, y in noeuds:
            if noeud.lettre is None:
                c.create_oval(x - 6, y - 6, x + 6, y + 6, fill=NOIR, outline=NOIR)
                continue
            sur = code in chemin
            fond = ROUGE if sur else JAUNE if noeud.lettre in self.lettres else BLANC
            c.create_oval(x - 14, y - 14, x + 14, y + 14, fill=fond, outline=NOIR, width=2)
            c.create_text(x, y, text=noeud.lettre, font=GRAS, fill=BLANC if sur else NOIR)


# --- Tests -----------------------------------------------------------------

if __name__ == '__main__':
    arbre = Noeud()
    inserer(arbre, ".", "E")
    print(arbre.droite)
    print("-------------------")

    # exercices 4 et 5
    arbre = construire_arbre()
    print(decoder(arbre, ".-"))
    print(decoder(arbre, "--.-"))
    print(decoder(arbre, "...-"))
    print(decoder(arbre, ""))
    print("-------------------")

    # exercice 6
    print(coder(arbre, "A"))
    print(coder(arbre, "Q"))
    print(coder(arbre, "O"))
    print(coder(arbre, "É"))
    print("-------------------")

    # exercice 7
    m = encoder_message(arbre, "SOS")
    print(decoder_message(arbre, m))
    for t in ["Hello World", "vive les arbres", "nsi terminale"]:
        print(decoder_message(arbre, encoder_message(arbre, t)))
    print("-------------------")

    #exercice 8 (Windows) : décommentez
    #jouer_message(arbre, "SOS")

    # bruiteur interactif : décommentez
    # while True:
    #     texte = input("Message à émettre (entrée vide pour quitter) : ")
    #     if texte == "":
    #         break
    #     jouer_message(arbre, texte)

    AppliMorse(arbre).fenetre.mainloop()