from random import randint, choice, sample
from PIL import Image, ImageTk

import customtkinter as ctk

"""
python3 -m venv .venv
source .venv/bin/activate
pip3 install bibliotheque/darkdetect-0.8.0-py3-none-any.whl
pip3 install bibliotheque/packaging-25.0-py3-none-any.whl
pip3 install bibliotheque/customtkinter-5.2.2-py3-none-any.whl
pip3 install bibliotheque/pillow-12.1.0-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
"""



# ======================
# VARIABLE GLOBALE
# ======================

journal = []
ETIQUETTES_PESTEL = ['Politique', 'Économique', 'Social', 'Technologique', 'Environnement', 'Légal']
case_clique=-1
nb_tours = 0
nb_tours_actuel = 0 
nb_action_actuel = 0
nb_action = 0

# ======================
# JARDIN & PLANTES
# ======================



class Jardin :
    """
    Le Jardin contient les plantes
    on peut réalisé differentte action dessus
    """
    def __init__(self,taille):
        self.jardin = [[None]*taille for e in range (taille)]
        self.recoltes= [] # pour le recolte des plantes
        self.investissements = [] # pour les investissement realisé par le joueur
        self.employés = [] # pour les employés du jardin
    def __str__(self):
        pass
       # return f"Jardin(taille={len(self.jardin)}, recoltes={self.recoltes})"
    def ajout_Plante(self,Plante,pos) :
        """
        ajoute une Plante du type Plante
        pos un tuple de la position de la Plantes a positioner
        """
        if self.jardin[pos[0]][pos[1]] != None :
            print(f'impossible : la position {pos} est deja occupee par une plante.')
            return False
        self.jardin[pos[0]][pos[1]] = Plante
        print(f'la Plante {Plante.type} plantee en position {pos}')
        return True
        
        
    def suprime_Plante(self,pos) :
        """
        Suprime une Plante du type Plante
        pos un tuple de la position de la Plantes a suprimé
        """
        if self.jardin[pos[0]][pos[1]] == None :
            print(f'impossible : la position {pos} est deja vide.')
            return False
        self.jardin[pos[0]][pos[1]] = None
        print(f'la Plante en position {pos} a ete supprimee')
        return True
     
    def arroser_plante(self,pos): 
        """
        Arrose la plante à la position `pos`.
        Retourne `False` si la position est invalide ou s'il n'y a pas de plante,
        `True` après avoir fait grandir la plante.
        """
        try: # essayer de récupérer la plante à la position donnée
            plante = self.jardin[pos[0]][pos[1]]
        except Exception: # si la position est invalide ou que on tombe sur une erreur on return false: cela signifie que y a pas de plante dns cette position 
            return False
        if plante is None:
            return False
        Plante.grandir(plante)
        return True
    # j'espere avoir etait clair dans mes explications

    def recolter(self,pos): #il nous faudra une varariable pour mettre tous nos recolter(en precisant le produit et la quantité recolté) 
        try:
            plante = self.jardin [pos[0]][pos[1]]
        except Exception:
            return False
        if plante == None:
            return False
        if plante.niveau <3:
            return f'La plante {plante.type} n\'est pas encore mure, niveau actuel: {plante.niveau}'
        nouvelle_recolte = {plante.type, plante.qualité}
        self.recoltes.append(nouvelle_recolte)
        self.jardin [pos[0]][pos[1]] = None #supprimer la plante du jardin après recolte dans cette position
        print(f'Recolte de la plante {plante.type} effectuée avec une qualite de {plante.qualité}.')
        return True
    
    def desherber(self,pos): 
        try:
            plante = self.jardin [pos[0]][pos[1]]
        except Exception:
            return False
        if plante == None:
            return False
        if hasattr(plante,'abimé'): # si la plante a une méthode abimé
            self.jardin [pos[0]][pos[1]] = None #supprimer la plante
        return True
    """
        #un employé qui sera spécialisé sur l'arrosage pourra arroser plusieur plante en une seul action
        def spésialisation_employé(self,employé,type_spésialisation):
        '''
        permet de spésialiser un employé dans un domaine
        '''
        employé.spésialisation = type_spésialisation"""
        

class Plante :
    '''
    une plante peu etre mis dans le jardin, elle a un niveau qui correspond a son niveau de maturité (0;3)
    la plante a aussi une qualité qui peut être impacté par les pecticide la meteo (0;3)
    la plante peu etre infecté par les insect
    '''
    #les attribut de la plante
    def __init__(self,id_plante,type_plante):
        self.id = id_plante
        self.type = type_plante
        self.niveau = 0
        self.qualité = 2
        self.infecté = False
    # pour pouvoir afficher une plante
    def __str__(self):
        return f"Plante(type={self.type}, niveau={self.niveau}, qualite={self.qualité}, infecte={self.infecté})"
    
    def grandir(self) :
        if self.niveau<3 and not self.infecté:
            self.niveau+=1
        
    def abimé(self):
        self.qualité -= 1
            
    def insect(self) :
        if self.infecté :
            self.qualité -= 1
        self.infecté = True
        
    def soin (self):
        self.qualité += 1

# ======================
# AFFICHAGE 
# ======================

        

### initialisation de la fenetre graphique ###
Mafenetre = ctk.CTk()
Mafenetre.geometry("700x700")
Mafenetre.title("Le Jardin")
Mafenetre.configure(bg="Dark")



### importation des images ###


journal_de_bord_image = ctk.CTkImage(light_image=Image.open("asset/journal_de_bord.png"),
                                  dark_image=Image.open("asset/journal_de_bord.png"),
                                  size=(70, 70))

mascotte = ctk.CTkImage(light_image=Image.open("asset/mascotte.png"),
                                  dark_image=Image.open("asset/mascotte.png"),
                                  size=(130, 200))

terre_image = ctk.CTkImage(light_image=Image.open("asset/fleur/Terre.png"),
                                  dark_image=Image.open("asset/fleur/Terre.png"),
                                  size=(80, 80))

### Création des Canvas ### 
jeu = ctk.CTkCanvas(Mafenetre, width=700, height=700 ,bg="#8DD618")
jeu.pack()

### Police custom tkinet ###
Titre = ctk.CTkFont(family="Arial", size=30, weight="bold")
texte = ctk.CTkFont(family="Times New Roman", size=20, weight="normal")



def affichage():
    '''
    permet la création de l'interface graphique avec tkinter 
    '''
    global jeu 
    button_journal = ctk.CTkButton(jeu, 
                                   text="", 
                                   command=affichage_journal_de_bord,
                                    image=journal_de_bord_image,
                                    corner_radius=50,
                                    width=70, height=70,
                                    fg_color="transparent",
                                     )
    button_journal.place(x=550, y=600)
    jardinier = ctk.CTkLabel(jeu,image=mascotte, text="")
    jardinier.place(x=10,y=480)



def afficher_jardin_print(jardin_pla):
    """
    Affiche le contenu du jardin avec les positions [ligne, colonne].
    Affiche '(vide)' pour les cases vides.
    """
    any_plant = any(cell is not None for row in jardin_pla.jardin for cell in row)
    if not any_plant:
        print("Aucune plante dans le jardin.")
        return
    for i, row in enumerate(jardin_pla.jardin):
        for j, cell in enumerate(row):
            if cell is None:
                print(f"[{i},{j}] : (vide)")
            else:
                print(f"[{i},{j}] : {cell}")
    """
    Le Jardin contient les plantes
    """
   
def affichage_journal_de_bord_print(liste_evenements):
    print("Journal de bord :")
    for cat, texte in liste_evenements:
        print(f"- {texte}")

 
def affichage_journal_de_bord():
    global journal
    

    '''
    lors de l'ouverture du journalm de bord
    affichage d'une page avec dedans l'affichage des actions
    
    '''
    
    long = len(journal)+2
    Journal = ctk.CTk()
    Journal.geometry("500x"+str(long*100))
    Journal.title("Journal de bord ")
    Journal.configure(bg="Dark")
    Affichage_journal = ctk.CTkCanvas(Journal,width=500, height=long*100 ,bg="#F5F5DC" )
    Affichage_journal.pack()
    titre  = ctk.CTkLabel(Affichage_journal, text="ACTUALITEES",width=200, height=50, text_color = 'black',font = Titre )
    titre.place(x=150,y=20)
    conteur = 120
    for elt in journal :
        
        print(str(elt[1][1]))
        label  = ctk.CTkLabel(Affichage_journal, text=str(elt[1][1]),width=200, height=50, text_color = 'black', font = texte, wraplength = 450 )
        label.place(x=50,y=conteur)
        conteur+=100
    Quitter = ctk.CTkButton(Affichage_journal, text = 'QUITTER', width=50,height=50,command=Journal.destroy)
    Quitter.place(x=225,y=conteur) 

    Journal.mainloop()

def affichage_création_jardin(): 
    global jeu,terre_image
    x_place= 200
    
    for i in range (3):
        y_place= 200
        for e in range (3):
            terre = ctk.CTkLabel(jeu,text = "", image = terre_image , height=80,width=80)
            terre.place(x= x_place,y=y_place)
            y_place+=100
        x_place+=100

def afficher_jardin ():
    global jeu,mon_jardin 
    affichage_création_jardin()
    ligne = 0
    colonne =0
    for elt in mon_jardin.jardin:
        for el in elt :
            if el == None :
                continue
            else : 
                
                chemin = "asset/fleur/"+str(el.type)+str(el.niveau)+".png"
                image_plante = ctk.CTkImage(light_image=Image.open(chemin),
                                    dark_image=Image.open(chemin),
                                    size=(80, 80))
                plante = ctk.CTkLabel(jeu,text = "", image = image_plante , height=80,width=80)
                plante.place(x=200+(100*colonne),y=200+(100*ligne))
            colonne+=1
        
        ligne +=1



def init_jauge():
    # P, E, S, T, E, L
    return [50, 50, 50, 50, 50, 50]

# ======================
# choix d'une case 
# ======================

def selectionner_case(numero):
    """Cette fonction est appelée quand on clique sur un bouton de choix"""
    global case_clique, boutons_selection,label_selection
    case_clique = numero
   
    
    for b in boutons_selection:
        b.destroy()
    label_selection.destroy()
    return case_clique

def choix_case():
    global jeu, boutons_selection, label_selection
    
    label_selection = ctk.CTkLabel(jeu, text='SELECTIONNER UNE CASE', fg_color='red', 
                                   width=200, height=20, text_color="white")
    label_selection.place(x=230, y=115)

    boutons_selection = []
    

    for i in range(1, 10):
     
        posX = 200 + ((i-1) % 3) * 100
        posY = 200 + ((i-1) // 3) * 100
        
      
        btn = ctk.CTkButton(jeu, text="", 
                             command=lambda n=i: selectionner_case(n), 
                             width=80, height=80, fg_color="brown")
        btn.place(x=posX, y=posY)
        boutons_selection.append(btn)
# ======================
# EVENEMENTS
# ======================

def charger_evenements(journal_bord):
    """Lit et parse le fichier `journal_bord.txt`.

    Renvoie une liste d'événements sous la forme [(types_evt, texte), ...].
    Spécialité: ingestion de données d'événements externes; ne modifie pas les jauges.
    """

    evenements = []

    with open(journal_bord, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            ligne = ligne.strip()
            if not ligne:
                continue

            try:
                # Contenu entre [ ]
                debut = ligne.index("[") + 1
                fin = ligne.index("]")
                types = ligne[debut:fin].split(",")

                # Conversion en liste d'entiers
                types_evt = [int(t.strip()) for t in types]

                # Texte entre guillemets
                debut_texte = ligne.index('"') + 1
                fin_texte = ligne.rindex('"')
                texte = ligne[debut_texte:fin_texte]

                evenements.append((types_evt, texte))

            except:
                print("⚠️ Ligne ignorée :", ligne)

    return evenements

def organiser_evenements_par_categorie(liste_evenements):
    categories = {i: [] for i in range(6)}

    for types_evt, texte in liste_evenements:
        for t in types_evt:
            categories[t].append((types_evt, texte))

    return categories

def choix_evenement_exterieur(categories, nb_categories=3):
    categories_disponibles = [c for c in categories if categories[c]]
    if not categories_disponibles:
        return []

    categories_choisies = sample(
        categories_disponibles,
        min(nb_categories, len(categories_disponibles))
    )

    evenements = []
    for cat in categories_choisies:
        texte = choice(categories[cat])
        categories[cat].remove(texte)
        evenements.append((cat, texte))

    return evenements


# ======================
# ACTIONS & CONSEQUENCES
# ======================

def charger_actions(fichier_actions):
    actions = {}  # dictionnaire pour stocker les actions

    with open(fichier_actions, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            ligne = ligne.strip()
            if not ligne:
                continue

            try:
                # [id_action]
                debut = ligne.index("[") + 1
                fin = ligne.index("]")
                id_action = ligne[debut:fin]

                # "Texte affiché"
                debut_txt = ligne.index('"') + 1
                fin_txt = ligne.rindex('"')
                texte = ligne[debut_txt:fin_txt]

                actions[id_action] = {
                    "texte": texte,
                }

            except Exception:
                print("⚠️ Ligne invalide :", ligne)

    return actions

    actions = {}

    with open(actions, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            ligne = ligne.strip()
            if not ligne:
                continue

            try:
                # [id_action]
                debut = ligne.index("[") + 1
                fin = ligne.index("]")
                id_action = ligne[debut:fin]

                # "Texte affiché"
                debut_txt = ligne.index('"') + 1
                fin_txt = ligne.rindex('"')
                texte = ligne[debut_txt:fin_txt]

                actions[id_action] = {
                    "texte": texte,
                }

            except Exception:
                print("⚠️ Ligne invalide :", ligne)

    return actions

def afficher_menu_actions(actions):
    print("\nActions disponibles :")
    for i, data in enumerate(actions.values(), start=1):
        print(f"{i} - {data['texte']}")
    print("0 - Terminer le tour")

def choisir_action(actions):
    afficher_menu_actions(actions)

    try:
        choix = int(input("Votre choix : "))
        if choix == 0:
            return None
        if 1 <= choix <= len(actions):
            return list(actions.keys())[choix - 1]
    except ValueError:
        pass

    print("❌ Choix invalide")
    return choisir_action(actions)

def recuperer_coordonnees():
    while True:
        try:
            x = int(input("Ligne : "))
            y = int(input("Colonne : "))
            return (x, y)
        except ValueError:
            print("Erreur récupération des coordonnées")

#______________________________________________________________
def modifie_jauge(PESTEL, index, delta):
    """Modifie la valeur d'une jauge PESTEL et borne la valeur entre 0 et 100.

    Rappel indices: 0=Politique, 1=Économique, 2=Social, 3=Technologique, 4=Environnement, 5=Légal.
    Utiliser cette fonction pour appliquer des impacts (+/-) sur les jauges.
    """
    if 0 <= index < len(PESTEL):
        PESTEL[index] = max(0, min(100, PESTEL[index] + delta))

#______________________________________________________________
def _normaliser_texte(s):
    """Normalise une chaîne pour permettre une recherche tolérante (comparaisons texte)."""
    return ''.join(c.lower() for c in s if c.isalnum() or c.isspace()).strip()


def charger_fiche_actions(path):
    """Charge la fiche compacte (fiche_actions_joueur.txt).

    Retourne un dict dont chaque cle est le texte d'événement normalisé et les valeurs
    sont deux entrées: 'pos' et 'neg' contenant {"tag": indice_jauge, "texte": action, "score": delta}.
    """
    fiche = {}
    import re
    # Lire et nettoyer les lignes non vides
    with open(path, encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]
    i = 0
    while i < len(lines):
        if lines[i].startswith("#"):
            # 1) Extraire le titre de l'événement (ligne commençant par #)
            evt = lines[i].strip("# ").strip()
            # ligne suivante: [tag],"action",+5 (action positive)
            try:
                pos_line = lines[i+1]
                neg_line = lines[i+2]
            except IndexError:
                # fiche mal formée -> arrêter
                break

            # parse_line récupère l'indice de jauge (tag), le texte de l'action et le score
            def recuperation_ind_jauge(l):
                debut = l.index("[") + 1
                fin = l.index("]")
                # tag : indice (0..5) de la jauge affectée
                tag = int(l[debut:fin].split(",")[0])
                # texte : la portion entre guillemets
                texte = l.split('"')[1]
                # score : la valeur numérique en fin de ligne (+5 ou -5)
                score_match = re.search(r'([+-]?\d+)$', l)
                score = int(score_match.group(1)) if score_match else 0
                return {"tag": tag, "texte": texte, "score": score}

            # Stocker sous une clé normalisée pour faciliter les recherches tolérantes
            fiche[_normaliser_texte(evt)] = {"pos": recuperation_ind_jauge(pos_line), "neg": recuperation_ind_jauge(neg_line)}
            # passer au bloc suivant
            i += 3
        else:
            i += 1
    return fiche


def recuperer_fiche_evenement(fiche, evt_text):
    """Recherche la fiche d'actions correspondant à `evt_text` via normalisation.

    Méthode: normaliser le texte d'événement puis effectuer une correspondance par sous-chaîne
    (permet d'être tolérant aux variations mineures de formulation).
    Renvoie (fiche_entry, cle_utilisee) ou (None, None) si aucune fiche trouvée.
    """
    key = _normaliser_texte(evt_text)
    for k in fiche:
        # Si la clé de fiche est contenue dans le texte de l'événement (ou inversement), on considère que c'est la même chose
        if k in key or key in k:
            return fiche[k], k
    return None, None

#______________________________________________________________
def appliquer_consequence(action, PESTEL, jardin):
    """Exécute une action identifiée par `action` et applique les effets correspondants.

    Actions gérées et impacts (exemples appliqués dans la fonction) :
    - 'ajouter_plante' : Économique -5 (coût), Politique +1 (image)
    - 'supprimer'      : Social -1 (mécontentement local)
    - 'arroser'        : Environnement -3 (consommation eau), Politique +1
    - 'recolter'       : Économique +5 (vente)
    - 'sarcler'        : Politique / image +1
    - 'soin'           : Politique / qualité +1

    Remarque : Ce sont des exemples d'impacts ; vous pouvez ajuster les valeurs pour l'équilibrage.
    """
    print(f"Action choisie : {action}")

    # --- ajouter_plante : demander position et type, ajouter la plante, appliquer coûts/effets ---
    if action == "ajouter_plante":
        pos = recuperer_coordonnees()  # demander coordonnées au joueur
        typ = input("Type de plante : ")  # demander type
        # générer un id simple basé sur le nombre de plantes existantes
        new_id = sum(1 for row in jardin.jardin for c in row if c is not None)
        plante = Plante(new_id, typ)
        # Si l'ajout réussit, appliquer des modifications de jauges
        if jardin.ajout_Plante(plante, pos):
            # coût économique lié à l'achat/plantation
            modifie_jauge(PESTEL, 1, -5)
            # léger effet d'image (politique / réputation)
            modifie_jauge(PESTEL, 0, +1)
        return

    # --- supprimer : retirer une plante, impact social si suppression mal perçue ---
    if action == "supprimer":
        pos = recuperer_coordonnees()
        if jardin.supprime_Plante(pos):
            modifie_jauge(PESTEL, 2, -1)  # baisse satisfaction locale
        return

    # --- arroser : effectue l'entretien, consomme de l'eau (impact Environnement) ---
    if action == "arroser":
        pos = recuperer_coordonnees()
        if jardin.arroser_plante(pos):
            # consommation d'eau -> impact négatif sur jauge Environnement (index 4)
            modifie_jauge(PESTEL, 4, -3)
            # petit effet positif sur l'image / qualité
            modifie_jauge(PESTEL, 0, +1)
        return

    # --- recolter : tenter de récolter une plante mûre et appliquer gain économique ---
    if action == "recolter":
        pos = recuperer_coordonnees()
        res = jardin.recolter(pos)
        if res is True:
            # récolte réussie -> rentrée d'argent
            modifie_jauge(PESTEL, 1, +5)
        else:
            # res contient le message d'erreur si plante pas mûre
            print(res)
        return

    # --- sarcler : enlever les mauvaises herbes ou plantes abîmées ---
    if action == "sarcler":
        pos = recuperer_coordonnees()
        if jardin.sarcler(pos):
            # amélioration d'image/qualité locale
            modifie_jauge(PESTEL, 0, +1)
        return

    # --- soin : soigner une plante, amélioration de sa qualité ---
    if action == "soin":
        pos = recuperer_coordonnees()
        try:
            plante = jardin.jardin[pos[0]][pos[1]]
        except Exception:
            plante = None
        if plante:
            plante.soin()
            modifie_jauge(PESTEL, 0, +1)
        else:
            # informer le joueur qu'il n'y a rien à soigner
            print("Aucune plante à soigner à cette position")
        return
    #_________________________________________________________________
    # --- afficher_jardin : affiche l'état actuel du jardin ---
    if action=="afficher_jardin":
        afficher_jardin(jardin)
        return

    # Si l'action n'est pas reconnue, le joueur est informé
    print("Action inconnue ou non gérée pour l'instant.")


# ======================
# BOUCLE DE JEU
# ======================

def fin_de_tour():
    global mon_jardin,journal,nb_tours,nb_tours_actuel,nb_action_actuel,nb_action
    print("Actions du joueur...")
    actions= charger_actions("actions.txt")
    ### actualisé les jauges pestel 
    print(
    f"Jauges PESTEL : "
    f"P={PESTEL[0]} E={PESTEL[1]} S={PESTEL[2]} "
    f"T={PESTEL[3]} En={PESTEL[4]} L={PESTEL[5]}"
    )

    #### EVENEMENT

    #### Prochain tour #### 
    nb_tours_actuel +1
    if nb_tours == nb_tours_actuel :
        ###fin 
        print("\n=== FIN DU JEU ===")




def faire_actions_joueur() :
    global nb_action_actuel
    print('A vous de jouer')
   
    ### action 
    ### Boutton fin de tour 
def tour(): 
    global mon_jardin,journal,nb_tours,nb_tours_actuel,nb_action_actuel,nb_action,evenements
    print(f"\n=== TOUR {nb_tours_actuel} ===")
   
    categories = organiser_evenements_par_categorie(evenements)
    journal = choix_evenement_exterieur(categories, 3)
    nb_action_actuel = nb_action
    # mettre un message comme quoi le journal de bord a ete mis a jour 

    afficher_jardin()
    faire_actions_joueur()

def jouer(tours):
    global mon_jardin,journal,nb_tours,nb_tours_actuel,evenements
    nb_tours_actuel = 0 
    nb_tours = tours
    PESTEL = init_jauge()

    # Création du jardin
    mon_jardin = Jardin(3)

    # Création de plantes
    p1 = Plante(0, "tomate")

    # Plantation
    mon_jardin.ajout_Plante(p1, (0, 0))

    evenements = charger_evenements("journal_bord.txt")
    tour()

 
        
        

       




    


# ======================
# LANCEMENT
# ======================

if __name__ == "__main__":
    jouer(1)


affichage()
choix_case()
Mafenetre.mainloop()