i = 0

class Samochod:

    def __init__(self,marka,aktualna_predkosc,maksymalna_predkosc,aktualna_pozycja):
        self.marka = marka
        self.aktualna_predkosc = aktualna_predkosc
        self.maksymalna_predkosc = maksymalna_predkosc
        self.aktualna_pozycja = aktualna_pozycja

    def przyspiesz(self,aktualna_predkosc,maksymalna_predkosc):
        if aktualna_predkosc + 10 <= maksymalna_predkosc:
            aktualna_predkosc += 10
            print("Samochód przyspieszył o 10 km/h")
        else:
            aktualna_predkosc = maksymalna_predkosc
            print("Samochód jedzie teraz z maksymalną prędkością")

    def hamuj(self,aktualna_predkosc):
        if aktualna_predkosc - 10 >= 0:
            aktualna_predkosc -= 10
            print("Samochód zahamował o 10 km/h")
        else:
            aktualna_predkosc = 0
            print("Samochód zatrzymał się")

    def pokaz_info(self,marka,aktualna_predkosc,maksymalna_predkosc, aktualna_pozycja):
        print(marka, aktualna_predkosc, maksymalna_predkosc, aktualna_pozycja)

class Droga:

    wszystkie_samochody = []

    def dodaj_samochód(self,wszystkie_samochody):
        wybor_marki = input("Jakiej marki jest ten samochód?: ")
        wybor_aktualnej_predkosci = input("Jaka jest aktualna prędkość tego samochodu?: ")
        wybor_maksymalnej_predkosci = input("Jaka jest maksymalna prędkość tego samochodu?: ")
        wybor_aktualnej_pozycji = input("Jaka jest aktualna pozycja tego samochodu?: ")
        nowy_samochod = Samochod(wybor_marki,wybor_aktualnej_predkosci,wybor_maksymalnej_predkosci,wybor_aktualnej_pozycji)
        wszystkie_samochody.append(nowy_samochod)

    def usun_samochod(self,wszystkie_samochody,wybor_samochodu):
        for i in range(len(wszystkie_samochody)):
            print(f"{i + 1} - {wszystkie_samochody[i]}")
            i += 1
        i = 0
        wybor_samochodu = int(input("Który numer chcesz usunąć?: "))
        del wszystkie_samochody[wybor_samochodu - 1]

    def pokaz_samochody(self,wszystkie_samochody):
        for i in range(len(wszystkie_samochody)):
            print(wszystkie_samochody[i])
            i += 1
        i = 0

    def dodaj_predkosc(self,wszystkie_samochody):
        for i in range(len(wszystkie_samochody)):
            print(f"{i + 1} - {wszystkie_samochody[i].marka}")
        i = 0
        wybor = int(input("Wybierz samochód: "))
        samochod = wszystkie_samochody[wybor - 1]
        samochod.przyspiesz()

    def zmniejsz_predkosc(self,wszystkie_samochody):
        for i in range(len(wszystkie_samochody)):
            print(f"{i + 1} - {wszystkie_samochody[i].marka}")
        i = 0
        wybor = int(input("Wybierz samochód: "))
        samochod = wszystkie_samochody[wybor - 1]
        samochod.hamuj()

    def sprawdz_kolizje(self, wszystkie_samochody):
        for i in range(len(wszystkie_samochody)):
            for j in range(i+1,len(wszystkie_samochody)):
                samochod1 = wszystkie_samochody[i]
                samochod2 = wszystkie_samochody[j]
                if abs(samochod1.aktualna_pozycja - samochod2.aktualna_pozycja) <= 5:
                    print(f"Kolizja {samochod1.marka} i {samochod2.marka} zderzyły się")
        i = 0

    def sprawdz_predkosc(self,wszystkie_samochody):
        for i in range(len(wszystkie_samochody)):
            if wszystkie_samochody[i].predkosc > 100:
                print(f"Samochód {wszystkie_samochody[i].marka} przekroczył prędkość")


    def symuluj(self,aktualna_pozycja, aktualna_predkosc):
        aktualna_pozycja += aktualna_predkosc / 10
        droga.sprawdz_kolizje(droga.wszystkie_samochody)
        droga.sprawdz_predkosc(droga.wszystkie_samochody)

droga = Droga()

while True:
    print("Co chcesz zrobić?")
    print("1 - Dodać prędkość do samochodu")
    print("2 - Zahamować samochodem")
    print("3 - Wyświetlić wszystkie samochody")
    print("4 - Dodać nowy samochód: ")
    print("5 - Usunąć samochód")
    print("6 - Uruchom symulacje")
    print("7 - Wyjdź")
    decyzja = int(input("Co wybierasz?: "))
    if decyzja == 1:
        droga.dodaj_predkosc(droga.wszystkie_samochody)
    elif decyzja == 2:
        droga.zmniejsz_predkosc(droga.wszystkie_samochody)
    elif decyzja == 3:
        droga.dodaj_predkosc(droga.wszystkie_samochody)
    elif decyzja == 4:
        droga.dodaj_samochód(droga.wszystkie_samochody)
    elif decyzja == 5:
        droga.usun_samochod(droga.wszystkie_samochody)
    elif decyzja == 6:
        droga.symuluj(droga.wszystkie_samochody)
    elif decyzja == 7:
        break
    else:
        print("Nie rozumiem, spróbuj jeszcze raz")