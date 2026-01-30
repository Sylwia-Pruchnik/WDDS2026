import csv
import random

class DataSet: 

    def __init__(self):
        self.dane=[]
        self.etykiety=[]
        self.zbior_treningowy=[]
        self.zbior_testowy=[]
        self.zbior_walidacyjny=[]

    def wczytaj_dane(self, sciezka, zawiera_etykiety):
        with open(sciezka, newline='') as f:
            reader = csv.reader(f)
            wszystkie_wiersze = list(reader)
            wszystkie_wiersze = [wiersz for wiersz in wszystkie_wiersze if wiersz]
            if zawiera_etykiety:
                self.etykiety = wszystkie_wiersze[0]
                self.dane = wszystkie_wiersze[1:]
            else: 
                self.etykiety=[]
                self.dane = wszystkie_wiersze


    def wypisz_etykiety(self):
        if len(self.etykiety) == 0:
           print("brak etykiet")
        else:
            print(self.etykiety)

    def wypisz_dataset(self, start=None, stop=None):
        podzbior = self.dane[start:stop]
        for wiersz in podzbior:
            print(wiersz)

    def podziel_dataset(self, treningowy, testowy, walidacyjny):
        if treningowy+testowy+walidacyjny > 100:
            print ("suma zbiorow nie moze przekraczac 100%")
            return

        wymieszane=random.sample(self.dane, len(self.dane))
        l_treningowy=round((treningowy/100)*len(self.dane))
        l_testowy=round((testowy/100)*len(self.dane))
        l_walidacyjny=round((walidacyjny/100)*len(self.dane))

        self.zbior_treningowy=wymieszane[0:l_treningowy]
        self.zbior_testowy=wymieszane[l_treningowy:l_treningowy+l_testowy]
        self.zbior_walidacyjny=wymieszane[l_treningowy+l_testowy:l_treningowy+l_testowy+l_walidacyjny]

        return  self.zbior_treningowy, self.zbior_testowy, self.zbior_walidacyjny

    def wypisz_klasy_decyzyjne(self):
        slownik={}
        for wiersz in self.dane:
            klasa=wiersz[-1] # założono ze klasa znajduje sie w ostatniej kolumnie
            if klasa in slownik:
                slownik[klasa]+=1
            else:
                slownik[klasa]=1

        unikalne_klasy=slownik.keys()
        for klasa in unikalne_klasy:
            print((klasa,slownik[klasa]))

    def wypisz_dataset_klasy(self, klasa):
        for wiersz in self.dane:
            if wiersz[-1] == klasa:
                print(wiersz)
                
    def zapisz_do_csv(self, lista_danych, nazwa_pliku):
        with open(nazwa_pliku, mode='w', newline='') as plik:
            writer = csv.writer(plik)
            writer.writerows(lista_danych)
        print(f"Zapisano dane do pliku: {nazwa_pliku}")
      

    
            




        

        
        
    
        
        