from random import*
from PIL import Image, ImageTk
import classe as cl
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
Action_joueur = []
ETIQUETTES_PESTEL = ['Politique', 'Économique', 'Social', 'Technologique', 'Environnement', 'Légal']
PESTEL = []
case_clique=-1
nb_tours = 0
nb_tours_actuel = 0 
nb_action_actuel = 0
nb_action = 3
nombre_actuialité = 43




# ======================
# SYSTEME DE CHARGEMENT DES ACTIONS 
# ======================

liste_action_possible = ['fin', 'planter', 'arroser', 'soin', 'insecticide', 'recolter']
def réalisé_actions(nb):
    """
    Réalise une action selon ça valeur.
    """
    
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

#______________________________________________________________
def modifie_jauge(PESTEL, action, actualité):
    """Modifie la valeur d'une jauge PESTEL et borne la valeur entre 0 et 100.
    en fonction de l'action réalisée par le joueur.
    si le joueur realise des action pestel, les jauges pestel sont modifiées en conséquence
    si les acction demander dans actualité ne sont pas realisé chute des jauges pestel

    Rappel indices: 0=Politique, 1=Économique, 2=Social, 3=Technologique, 4=Environnement, 5=Légal.
   
    
    """
def choix_evenement(PESTEL): 
    liste = []
    i = 1
    for elt in PESTEL :
        if elt > 80 :
            liste.append(i)
        elif elt < 30 :
            liste.append(-i)
        i+=1
    return liste
        

def evenement(PESTEL):
    """Gère les événements en fonction des jauges PESTEL.
    Si une jauge est trop basse, un événement négatif se produit.
    Si une jauge est trop haute, un événement positif se produit.
    """
    ev = choix_evenement 
    for elt in ev :
        if elt > 0 :
            if elt == 1 :
                print("Le gouvernement voos soutien vous debloquer de nouvelle subvention :une plantes gratuite ")
            elif elt == 2 :
                print("meilleur rentabilité : prochaine plante recolté vaut double ")
            elif elt == 3 :
                print("une nouvelle mode est arrivé vous debloquer une plantes ")
            elif elt == 4 :
                print("une nouvelle technologies decouverte : toute vos plantes sont arrosés ")
            elif elt == 5 :
                print("label bio : bonus a la fin ")
            elif elt == 6 :
                print("confiances des partenaires: vous gagner une action au prochain tour ")
            
        else :
            if elt == -1 :
                print("instabilité politique : vous perdez une action")
            elif elt == -2 :
                print("inflation: peu plus acheter de plantes ")
            elif elt == -3 :
                print("une nouvelle mode est arrivé vous debloquer une plantes ")
            elif elt == -4 :
                print("obsolecsence des produits : certaine plantes été infecté ")
            elif elt == -5 :
                print("A cause de la polution et du rechauffement climatique une tempete s'abats : vous perdez une plantes ")
            elif elt == -6 :
                print("proces vous ne respecter pas les normes : vous perdez une plante recolté ")

            

# ======================
# BOUCLE DE JEU
# ======================

def fin_de_tour():
    global mon_jardin,journal,nb_tours,nb_tours_actuel,nb_action_actuel,nb_action,Action_joueur,PESTEL
    print("Actions du joueur...")
    print(Action_joueur)
    modifie_jauge(PESTEL, Action_joueur, journal)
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