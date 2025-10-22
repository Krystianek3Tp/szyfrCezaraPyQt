alfabet = ["a","b","c","d","e","f","g","h","i","j","k","l",
           "m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
tekst_do_zaszyfrowania = input("Wpisz tekst do zaszyfrowania: ")
klucz = input("Podaj klucz: ")
def Szyfruj(tekst, klucz):
    zaszyfrowany_tekst = ""
    for znak in tekst:
        if znak in alfabet:
            index = alfabet.index(znak)
            nowy_index = (index + klucz) % len(alfabet)
            zaszyfrowany_tekst += alfabet[nowy_index]
        else:
            zaszyfrowany_tekst += znak
    return zaszyfrowany_tekst

print(Szyfruj(tekst_do_zaszyfrowania, int(klucz)))
