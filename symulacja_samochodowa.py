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
        wybor = int(input("Wybierz samochód: "))
        samochod = wszystkie_samochody[wybor - 1]
        samochod.przyspiesz()


def symuluj(aktualna_pozycja, aktualna_predkosc):
    aktualna_pozycja += aktualna_predkosc / 10

while True:
    print("Co chcesz zrobić?")
    print("1 - Dodać prędkość do samochodu")
    print