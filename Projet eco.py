from random import*
from PIL import Image, ImageTk

import customtkinter as ctk

"""
python3 -m venv .venv
source .venv/bin/activate
pip3 install bibliotheque/darkdetect-0.8.0-py3-none-any.whl
pip3 install bibliotheque/packaging-23.2-py3-none-any.whl
pip3 install bibliotheque/customtkinter-5.2.2-py3-none-any.whl
pip3 install bibliotheque/pillow-12.1.0-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
"""


class Jardin :
    """
    Le Jardin contient les plantes
    on peut réalisé differentte action dessus
    """
    def __init__(self,taille):
        self.jardin = [[None]*taille for e in range (taille)]
    
    def ajout_Plante(self,pos,Plante) :
        """
        ajoute une Plante du type Plante
        pos un tuple de la position de la Plantes a positioner
        """
        if self.jardin[pos[0],pos[1]] != None :
            return False
        self.jardin[pos[0],pos[1]] = Plante
        return True 
        
        
    def suprime_Plante(self,pos) :
        """
        Suprime une Plante du type Plante
        pos un tuple de la position de la Plantes a suprimé
        """
        if self.jardin[pos[0],pos[1]] == None :
            return False
        self.jardin[pos[0],pos[1]] = None
        return True 
    
class Plante :
    '''
    une plante peu etre mis dans le jardin, elle a un niveau qui correspond a son niveau de maturité (0;3)
    la plante a aussi une qualité qui peut être impacté par les pecticide la meteo (0;3)
    la plante peu etre infecté par les insect
    '''
    def __init__(self,id_plante,type_plante):
        self.id = id_plante
        self.type = type_plante
        self.niveau = 0
        self.qualité = 2
        self.infecté = False
        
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

### Création des Canvas ### 
jeu = ctk.CTkCanvas(Mafenetre, width=700, height=700 ,bg="#8DD618")
jeu.pack()

### Police custom tkinet ###
Titre = ctk.CTkFont(family="Arial", size=30, weight="bold")
texte = ctk.CTkFont(family="Times New Roman", size=15, weight="normal")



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


liste_evenement_externe = ["evenement 1","evenement 2", "evenement 3"]

 
def affichage_journal_de_bord () :
    global liste_evenement_externe

    '''
    lors de l'ouverture du journalm de bord
    affichage d'une page avec dedans l'affichage des actions
    
    '''
    
    long = len(liste_evenement_externe)+2
    Journal = ctk.CTk()
    Journal.geometry("300x"+str(long*100))
    Journal.title("Journal de bord ")
    Journal.configure(bg="Dark")
    Affichage_journal = ctk.CTkCanvas(Journal,width=300, height=long*100 ,bg="#F5F5DC" )
    titre =  jardinier = ctk.CTkLabel(Journal, text="ACTUALITEES",width=200, height=50, text_color = 'black',font = Titre )
    titre.place(x=50,y=20)
    conteur = 120
    for elt in liste_evenement_externe :
        label = jardinier = ctk.CTkLabel(Journal, text=elt,width=200, height=50, text_color = 'black', font = texte )
        label.place(x=50,y=conteur)
        conteur+=100
    Quitter = ctk.CTkButton(Journal, text = 'QUITTER', width=50,height=50,command=Journal.destroy)
    Quitter.place(x=125,y=conteur) 

    Journal.mainloop()

def affichage_création_jardin(): 
    global jeu 
    x_place= 200
    
    for i in range (3):
        y_place= 200
        for e in range (3):
            terre = ctk.CTkLabel(jeu,text = "", bg_color = 'brown', height=80,width=80)
            terre.place(x= x_place,y=y_place)
            y_place+=100
        x_place+=100

def affichage_jardin ():
    global jeu,Jardin 
    affichage_création_jardin()
    ligne = 0
    colonne =0
    for elt in Jardin.jardin():
        if elt == None :
            continue
        else : 
            
            chemin = "asset/fleur/"+str(elt.type)+str(elt.niveau)+".png"
            image_plante = ctk.CTkImage(light_image=Image.open(chemin),
                                  dark_image=Image.open(chemin),
                                  size=(80, 80))
            plante = ctk.CTkLabel(jeu,text = "", bg_color = 'brown', height=80,width=80, image = image_plante )
            plante.place(x=200+(100*colonne),y=200+(100*ligne))
        colonne+=1
        if colonne == 3 :
            colonne = 0
            ligne +=1

    
def init_jauge() :
    '''
    initialisation des differentes jauges du model PESTEL du joueur
    '''
    P = 50
    E = 50
    S = 50
    T = 50
    En = 50
    L = 50
    return (P,E,S,T,En,L)



        
def choix_evenement_exterieur (nb) :
    '''
    permet de choisir dans un fichier externe les evenement exterieur qui vont arrivé
    permet d'avoir une liste pour savoir quelle type d'evenement il s'agit (PESTEL)
    
    '''
    liste_evenement_externe = []
    type_evenement_externe = []
    for e in range (nb):
        type_evenement_externe.append(randint(0,5))
        
        
        
def action(list_act,type_evenement_externe,PESTEL) :
    '''
    le joueur fait des actions permet de mettre a jour ses jauges pestel, en fonction des type d'action et
    d'evenement les bon choix augment beaucoup les jauges les autre choix augmentent moins les jauges
    et les choix manquant fait dessendre les jauges
    '''
        
        
def evenement (PESTEL):
    '''
    permet avec les jauges PESTEL du joueur de determiné des evenement qui vont arrivé sur le jardin
    negativement et positivement
    '''
    
    
    
    
def jouer (): 
    '''
    Lance le jeu
    '''
        
        

        
        
        



affichage()

affichage_création_jardin()




Mafenetre.mainloop()