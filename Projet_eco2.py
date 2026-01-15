from random import*
from PIL import Image, ImageTk
import classe as cl
import customtkinter as ctk

"""
python3 -m venv .venv
source .venv/bin/activate
pip3 install bibliotheque/darkdetect-0.8.0-py3-none-any.whl

pip3 install bibliotheque/customtkinter-5.2.2-py3-none-any.whl
pip3 install bibliotheque/pillow-12.1.0-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
"""



# ======================
# VARIABLE GLOBALE
# ======================

journal = []
Action_joueur = []
conséquences_pestel = []
ETIQUETTES_PESTEL = ['Politique', 'Économique', 'Social', 'Technologique', 'Environnement', 'Légal']
PESTEL = []
case_clique=-1
nb_tours = 0
nb_tours_actuel = 0 
nb_action_actuel = 0
nb_action = 3
nombre_actuialité = 43
seuil_bas = 20
seuil_haut = 80




# ======================
# SYSTEME DE CHARGEMENT DES ACTIONS 
# ======================

liste_action_possible = ['fin', 'planter', 'arroser', 'soin', 'insecticide', 'recolter']

def charger_types_plantes():
    """
    Charge les types de plantes depuis le fichier type_plantes.txt
    
    Retour:
    -------
    list : Liste des noms de plantes disponibles
    """
    types_plantes = []
    try:
        with open('type_plantes.txt', 'r', encoding='utf-8') as fichier:
            lignes = fichier.readlines()
            for ligne in lignes:
                if ligne.strip():  # Ignorer les lignes vides
                    # Extraire le nom entre les crochets
                    nom = ligne.split('[')[1].split(']')[0].strip()
                    types_plantes.append(nom)
            
    except FileNotFoundError:
        print("Erreur : Fichier type_plantes.txt non trouvé")
        types_plantes = ['tomate']  # Valeur par défaut
    
    return types_plantes

# Charger les types de plantes au démarrage
types_plantes_disponibles = charger_types_plantes()

def réalisé_actions(nb):
    """
    Réalise une action selon sa valeur.
    
    Paramètres:
    -----------
    nb : int
        Le numéro de l'action à réaliser
        0 = fin (ne rien faire)
        1 = planter une nouvelle plante
        2 = arroser une plante
        3 = soin d'une plante
        4 = insecticide (traiter les parasites)
        5 = recolter une plante
    """
    global mon_jardin
    
    if nb == 0:  # fin
        print("Tour terminé")

        
    elif nb == 1:  # planter
        print("Planter une nouvelle plante")
        print("\nTypes de plantes disponibles :")
        for i, plante in enumerate(types_plantes_disponibles, 1):
            print(f"  {i}. {plante}")
        
        # Demander le type de plante
        try:
            choix_type = int(input(f"Choisissez le type de plante (1-{len(types_plantes_disponibles)}) : "))
            if 1 <= choix_type <= len(types_plantes_disponibles):
                type_plante = types_plantes_disponibles[choix_type - 1]
            else:
                print("Choix invalide")
                type_plante = types_plantes_disponibles[0]
        except (ValueError, IndexError):
            print("Choix invalide")
            type_plante = types_plantes_disponibles[0]
        
        # Demander la position
        print("\nPosition dans le jardin (0-2 pour les deux axes) :")
        try:
            pos_i = int(input("Ligne (0-2) : "))
            pos_j = int(input("Colonne (0-2) : "))
            
            if not (0 <= pos_i < mon_jardin.taille and 0 <= pos_j < mon_jardin.taille):
                print("Position invalide (doit être entre 0 et 2)")
                return
            
            if mon_jardin.jardin[pos_i][pos_j] is not None:
                print("Cette case est déjà occupée")
                return
            
            # Créer et planter la nouvelle plante
            nouvelle_plante = cl.Plante(1, type_plante) # Niveau initial 1
            mon_jardin.ajout_Plante(nouvelle_plante, (pos_i, pos_j))
            print(f"✓ Plante ({type_plante}) plantée en position ({pos_i}, {pos_j})")
            
        except ValueError:
            print("Erreur : veuillez entrer des nombres valides")
        
    elif nb == 2:  # arroser
        print("Arroser toutes les plantes")
        # Arroser toutes les plantes du jardin
        plantes_arrosées = 0
        for i in range(mon_jardin.taille):
            for j in range(mon_jardin.taille):
                if mon_jardin.jardin[i][j] is not None:
                    mon_jardin.arroser_plante((i, j))
                    plantes_arrosées += 1
        if plantes_arrosées > 0:
            print(f"✓ {plantes_arrosées} plante(s) arrosée(s)")
        else:
            print("Aucune plante à arroser")
        
    elif nb == 3:  # soin
        print("Donner du soin à une plante")
        # Soigner une plante abimée ou infectée
        for i in range(mon_jardin.taille):
            for j in range(mon_jardin.taille):
                plante = mon_jardin.jardin[i][j]
                if plante is not None and (plante.infecté or plante.qualité < 3):
                    # Appeler la méthode soin() de la plante
                    plante.soin()
                    if plante.infecté:
                        plante.infecté = False
                    print(f"✓ Plante en position ({i}, {j}) soignée")
                    return
        print("Aucune plante à soigner")
        
    elif nb == 4:  # insecticide
        print("Traiter les insectes")
        # Traiter la première plante infectée
        for i in range(mon_jardin.taille):
            for j in range(mon_jardin.taille):
                plante = mon_jardin.jardin[i][j]
                if plante is not None and plante.infecté:
                    plante.infecté = False
                    plante.qualité = max(0, plante.qualité - 1)
                    print(f"Plante en {(i, j)} traitée")
                    return
        print("Aucune plante infectée")
        
    elif nb == 5:  # recolter
        print("Récolter une plante")
        # Récolter la première plante mûre
        plantes_recoltées = 0
        for i in range(mon_jardin.taille):
            for j in range(mon_jardin.taille):
                plante = mon_jardin.jardin[i][j]
                if plante is not None and plante.niveau == 3:
                    mon_jardin.recolter((i, j))
                    plantes_recoltées += 1
        if plantes_recoltées > 0:
            print(f"✓ {plantes_recoltées} plante(s) récoltée(s)")
        else:
            print("Aucune plante mûre à récolter")
    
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
        
        print(str(elt[1]))
        label  = ctk.CTkLabel(Affichage_journal, text=str(elt[1]),width=200, height=50, text_color = 'black', font = texte, wraplength = 450 )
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

def Charger_Actualité(ligne_choix):
    """Lit le fichier et le transforme en tuple `journal_bord.txt`.

    Renvoie une liste d'événements sous la forme [(types_evt, texte), ...].
    Spécialité: ingestion de données d'événements externes; ne modifie pas les jauges.
    """

    

    Actualités = []
    fichier = open('journal_bord.txt', "r", encoding="utf-8")
    lignes = fichier.readlines()
    fichier.close()

    # On commence à l'index 1 pour sauter la ligne "model"
    for i in ligne_choix:
        ligne = lignes[i].strip()
        
        if ligne: # On vérifie juste que la ligne n'est pas vide
            parties = ligne.split('"') # Découpe la ligne par les guillemets
            
            # 1. On récupère les chiffres dans les premiers crochets [0,4]
            pestel_brut = parties[0].split('[')[1].split(']')[0]
            # On transforme en liste de chiffres (ex: [0, 4])
            indices = [int(x) for x in pestel_brut.split(',')]
            
            # 2. Le texte est entre les guillemets
            texte = parties[1]
            
            # 3. L'action est dans les derniers crochets [0]
            action_brut = parties[2].split('[')[1].split(']')[0]
            action = int(action_brut)
            
            # On ajoute le tuple (indices, texte, action)
            Actualités.append((indices, texte, action))
            
    return Actualités


def choix_evenement_exterieur(nb_evenements):
    global nombre_actuialité
    """Choisit aléatoirement des événements externes à afficher dans le journal de bord.
    """
    liste = []
    for _ in range (nb_evenements):
        liste.append(randint(13, nombre_actuialité))
    return Charger_Actualité(liste)


# ======================
# ACTIONS & CONSEQUENCES
# ======================


        

def afficher_menu_actions(actions):
    print("\nActions disponibles :")
    for i, data in enumerate(actions.values(), start=1):
        print(f"{i} - {data['texte']}")
    print("0 - Terminer le tour")

def choisir_action(actions):
    """permet de savoir quelle action le joueur a choisie parmis celles proposées 
    et la realise lk'action stocker dfans le fichier action 
    """

def charger_consequences_evenements_pestel(fichier):
    """
    Charge les événements PESTEL depuis un fichier.
    Retour :
    {
        0: {"positif": "...", "negatif": "..."},
        ...
    }
    """
    consequences = {}

    with open(fichier, "r", encoding="utf-8") as f:
        lignes = [l.strip() for l in f.readlines() if l.strip()]

    for i in range(0, len(lignes), 2):
        idx_pos = int(lignes[i].split("[")[1].split("]")[0])
        texte_pos = lignes[i].split('"')[1]

        idx_neg = int(lignes[i+1].split("[")[1].split("]")[0])
        texte_neg = lignes[i+1].split('"')[1]

        consequences[idx_pos] = {
            "positif": texte_pos,
            "negatif": texte_neg
        }

    return consequences

EVENEMENTS_PESTEL = charger_consequences_evenements_pestel("consequences_evenement.txt")   

def evenement(PESTEL):
    global journal, mon_jardin, nb_action

    for idx, valeur in enumerate(PESTEL):

        # ----- ÉVÉNEMENT NÉGATIF -----
        if valeur < seuil_bas:
            texte = EVENEMENTS_PESTEL[idx]["negatif"]
            journal.append((idx, texte))

            if idx in (0, 5):  # Politique / Légal
                nb_action = max(1, nb_action - 1)

            elif idx in (1, 4):  # Économie / Environnement
                for ligne in mon_jardin.jardin:
                    for plante in ligne:
                        if plante:
                            plante.qualité = max(0, plante.qualité - 1)

            elif idx == 2:  # Social
                for ligne in mon_jardin.jardin:
                    for plante in ligne:
                        if plante:
                            plante.niveau = max(0, plante.niveau - 1)

            elif idx == 3:  # Technologie
                for ligne in mon_jardin.jardin:
                    for plante in ligne:
                        if plante:
                            plante.infecté = True

        # ----- ÉVÉNEMENT POSITIF -----
        elif valeur > seuil_haut:
            texte = EVENEMENTS_PESTEL[idx]["positif"]
            journal.append((idx, texte))

            if idx in (0, 5):  # Politique / Légal
                nb_action += 1

            elif idx in (1, 2):  # Économie / Social
                for ligne in mon_jardin.jardin:
                    for plante in ligne:
                        if plante:
                            plante.qualité = min(3, plante.qualité + 1)

            elif idx == 3:  # Technologie
                for ligne in mon_jardin.jardin:
                    for plante in ligne:
                        if plante:
                            plante.infecté = False

            elif idx == 4:  # Environnement
                for ligne in mon_jardin.jardin:
                    for plante in ligne:
                        if plante and plante.niveau < 3:
                            plante.niveau += 1


#______________________________________________________________

def traiter_actualités(PESTEL, actions_joueur, actualités):
    """
    Traite les actualités en fonction des actions du joueur.
    
    Paramètres:
    -----------
    PESTEL : list
        Les jauges PESTEL [P, E, S, T, En, L]
    actions_joueur : list
        Liste des numéros d'actions effectuées par le joueur
    actualités : list
        Liste des actualités [(indices_pestel, texte, action_demandée), ...]
    
    Retour:
    -------
    PESTEL : list
        Les jauges mises à jour
    """
    
    # Vérifier pour chaque actualité si l'action demandée a été réalisée
    for indices_pestel, texte, action_demandée in actualités:
        
        if action_demandée in actions_joueur:
            # L'action demandée a été réalisée : augmenter les jauges
            for idx in indices_pestel:
                PESTEL[idx] = min(100, PESTEL[idx] + 10)
            print(f"✓ Action correcte pour: {texte}")
        else:
            # L'action n'a pas été réalisée : diminuer les jauges
            for idx in indices_pestel:
                PESTEL[idx] = max(0, PESTEL[idx] - 15)
            print(f"✗ Action manquante pour: {texte}")
    
    # Borne les valeurs entre 0 et 100
    PESTEL = [max(0, min(100, val)) for val in PESTEL]
    
    return PESTEL


def modifie_jauge(PESTEL, actions_joueur, actualités):
    """
    Modifie les valeurs des jauges PESTEL en fonction des actions du joueur et des actualités.
    Wrapper pour traiter_actualités pour compatibilité.
    
    Paramètres:
    -----------
    PESTEL : list
        Les jauges PESTEL [P, E, S, T, En, L]
    actions_joueur : list
        Liste des numéros d'actions effectuées par le joueur
    actualités : list
        Liste des actualités
    
    Retour:
    -------
    PESTEL : list
        Les jauges mises à jour
    """
    return traiter_actualités(PESTEL, actions_joueur, actualités)
    

def consequence_evenement(PESTEL):
    global journal

    for i, valeur in enumerate(PESTEL):

        # ÉVÉNEMENT NÉGATIF
        if valeur <= seuil_bas:
            texte = EVENEMENTS_PESTEL[i]["negatif"]
            print(texte)
            journal.append((i, texte))

        # ÉVÉNEMENT POSITIF
        elif valeur >= seuil_haut:
            texte = EVENEMENTS_PESTEL[i]["positif"]
            print(texte)
            journal.append((i, texte))


# ======================
# BOUCLE DE JEU
# ======================

def fin_de_tour():
    global mon_jardin,journal,nb_tours,nb_tours_actuel,nb_action_actuel,nb_action,Action_joueur,PESTEL
    print("Actions du joueur...")
    print(Action_joueur)
    PESTEL = modifie_jauge(PESTEL, Action_joueur, journal)
    consequence_evenement(PESTEL)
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
    global nb_action_actuel,Action_joueur,liste_action_possible
    print('A vous de jouer')
    action = ""
    while action != 'fin' and nb_action_actuel >0 :
        nb = int(input(f'Vous avez {nb_action_actuel} actions, quelle action voulez-vous faire ? (entrez le numéro de l\'action ou "fin" pour terminer le tour) '))
        action=liste_action_possible[nb]
        print('vous avez choisi l\'action : ', action)
        Action_joueur.append(nb)
        if nb != 0:
            nb_action_actuel -=1
            réalisé_actions(action)
    fin_de_tour()
    ### action 
    ### Boutton fin de tour 
def tour(): 
    global mon_jardin,journal,nb_tours,nb_tours_actuel,nb_action_actuel,nb_action,Action_joueur
    print(f"\n=== TOUR {nb_tours_actuel} ===")
    
    journal = choix_evenement_exterieur( 3)
    nb_action_actuel = nb_action
    Action_joueur = []

    # mettre un message comme quoi le journal de bord a ete mis a jour 

    afficher_jardin()
    faire_actions_joueur()

    # consequences pestel
    evenement(PESTEL)

def jouer(tours):
    global mon_jardin,journal,nb_tours,nb_tours_actuel,PESTEL
    nb_tours_actuel = 0 
    nb_tours = tours
    PESTEL = init_jauge()

    # Création du jardin
    mon_jardin = cl.Jardin(3)

    # Création de plantes
    p1 = cl.Plante(0, "tomate")

    # Plantation
    mon_jardin.ajout_Plante(p1, (0, 0))

    tour()

 
        
        

       




    


# ======================
# LANCEMENT
# ======================

if __name__ == "__main__":
    jouer(1)


affichage()
choix_case()
Mafenetre.mainloop()