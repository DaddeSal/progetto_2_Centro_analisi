#---PARTE 1---

#primo paziente
nome_1 = "Mario"
cognome_1= "Rossi"
codice_fiscale_1 = "MRRSS100"
eta_1 = 45
peso_1 = 78.5
analisi_1 = ["emocromo","glicemia","colesterolo"]

#secondo paziente
nome_2 = "Fabio"
cognome_2 = "BIanchi"
codice_fiscale_2 = "FBBNC100"
eta_2 = 80
peso_2 = 65.3
analisi_2 = ["emocromo","glicemia","colesterolo","tampone", "Urinocultura"]

#terzo paziente
nome_3 = "Gianni"
cognome_3 = "Orsi"
codice_fiscale_3 = "GNNRS100"
eta_3 = 26
peso_3 = 112.7
analisi_3 = ["emocromo","glicemia","colesterolo","Urinocultura","creatinina"]


#---PARTE 2---

class Paziente:
    def __init__(self,nome,cognome,codice_fiscale,eta,peso,analisi_effettuate,risultati_analisi):
        self.nome = nome
        self.cognome = cognome
        self.codice_fiscale = codice_fiscale
        self.eta = eta
        self.peso = peso
        self.analisi_effettuate = analisi_effettuate
        self.risultati_analisi = risultati_analisi

    
    def scheda_personale(self):
        return(f'''Nome: {self.nome}
Cognome: {self.cognome}
Codice Fiscale: {self.codice_fiscale}
Eta: {self.eta}
Peso: {self.peso}
Analisi effettuate: {self.analisi_effettuate}''')
    
    def statistiche_analisi(self): #PARTE 4
        
        media_paziente = np.mean(self.risultati_analisi)
        valore_min = np.min(self.risultati_analisi)
        valore_max = np.max(self.risultati_analisi)
        deviaz_standard = np.std(self.risultati_analisi)
        return(f"media: {media_paziente}\nValore minimo: {valore_min}\nValore massimo: {valore_max}\nDeviazione standard: {deviaz_standard}")
    


class Medico:
    
    def __init__(self,nome,cognome,specializzazione ):
        self.nome= nome
        self.cognome = cognome
        self.specializzazione = specializzazione
    
    def visita_paziente(self,paziente):
        print(f"Il Dott.{self.cognome} sta visitando {paziente.nome} {paziente.cognome}")
        

class Analisi:
    def __init__(self,tipo_analisi,risultato_numerico):
        self.tipo_analisi = tipo_analisi
        self.risultato_numerico = risultato_numerico
    
    def valuta(self):
        if self.risultato_numerico > 100:
            return ("Stai messo male")
        elif self.risultato_numerico >= 30 and self.risultato_numerico <= 100:
            return ("Stai bene")
        else:
            return ("stai benissimo")

#----PARTE 3----
import numpy as np

risultati_esami_glicemia = np.array([50,40,70,20,34,67,45,23,80,120])
media = np.mean(risultati_esami_glicemia)
print ("Media valori: ",media)
valore_massimo = np.max(risultati_esami_glicemia)
print("\nValore massimo: ",valore_massimo)
valore_minimo = np.min(risultati_esami_glicemia)
print("\nValore minimo: ",valore_minimo)
deviazione = np.std(risultati_esami_glicemia)
print ("\nDeviazione standard: ", deviazione)

#----- PARTE 5 -----
if __name__=="__main__":
    print("Ecco il programma principale")

    medico_1 = Medico("Piero","Bassi","cardiologo")

    medico_2 = Medico("Anna","Filli","Neurologa")

    medico_3 = Medico("Filippo","Cerci","ematologo")


    paziente_1 = Paziente("Luigi", "Verga", "VRGLGU80", 45, 78.5, 
                         ["Glicemia", "Colesterolo", "Trigliceridi"], 
                         np.array([110, 210, 160]))
    
    paziente_2 = Paziente("Anna", "Neri", "NRANNA92", 34, 55.0, 
                         ["Glicemia", "Ferro", "Azotemia"], 
                         np.array([85, 65, 40]))
    
    paziente_3 = Paziente("Marco", "Bruni", "BRNMRC70", 56, 90.2, 
                         ["Glicemia", "Pressione Max", "Pressione Min"], 
                         np.array([140, 135, 85]))

    paziente_4 = Paziente("Sofia", "Galli", "GLLSF003", 23, 62.1, 
                         ["Glicemia", "Vitamina D", "Sodio"], 
                         np.array([90, 28, 142]))
    
    paziente_5 = Paziente("Antonio", "Russo", "RSSNTN65", 61, 83.4, 
                         ["Glicemia", "Acido Urico", "Creatinina"], 
                         np.array([105, 6.5, 1.1]))

    print(paziente_1.scheda_personale())
    print(paziente_2.scheda_personale())
    print(paziente_3.scheda_personale())
    print(paziente_4.scheda_personale())
    print(paziente_5.scheda_personale())

    medico_1.visita_paziente(paziente_3)
    medico_2.visita_paziente(paziente_5)
    medico_3.visita_paziente(paziente_1)

    print(paziente_1.statistiche_analisi())
    print(paziente_2.statistiche_analisi())
    print(paziente_3.statistiche_analisi())
    print(paziente_4.statistiche_analisi())
    print(paziente_5.statistiche_analisi())
