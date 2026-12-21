
import pandas as pd
import random

def generuj_towary(seed=42) -> pd.DataFrame:
    """
    Generuje początkowy zestaw 6-8 towarów dla magazynu elektronicznego.
    Używa random.Random(seed) w celu zapewnienia powtarzalności.
    """
    rnd = random.Random(seed)
    nazwy_towarow = [
        "Laptop ASUS ZenBook",
        "Monitor Dell 27'",
        "Mysz bezprzewodowa Logitech",
        "Klawiatura mechaniczna Keychron",
        "Słuchawki wygłuszające Sony",
        "Dysk SSD Kingston 1TB",
        "Karta graficzna RTX 4060"
    ]
    
    dane = []
    for towar in nazwy_towarow:
        liczba = rnd.randint(5, 50)  # Losowa liczba sztuk od 5 do 50
        dane.append({"nazwa": towar, "liczba": liczba})
        
    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Rejestruje przyjęcie towaru do magazynu.
    Zwraca nową kopię DataFrame.
    """
    if n <= 0:
        raise ValueError("Ilość przyjęcia musi być większa od zera.")
    
    df_copy = df.copy()
    nazwa_strip = nazwa.strip()
    
    # Sprawdzamy czy towar już istnieje w tabeli (ignorując wielkość liter)
    maska = df_copy["nazwa"].str.lower() == nazwa_strip.lower()
    
    if maska.any():
        # Aktualizujemy liczbę sztuk
        indeks = df_copy[maska].index[0]
        nowa_wartosc = int(df_copy.at[indeks, "liczba"]) + n
        df_copy.at[indeks, "liczba"] = nowa_wartosc
    else:
        # Dodajemy nowy towar na koniec tabeli za pomocą pd.concat
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_strip, "liczba": n}])
        df_copy = pd.concat([df_copy, nowy_wiersz], ignore_index=True)
        
    return df_copy

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Rejestruje wydanie towaru z magazynu.
    Zwraca nową kopię DataFrame. Zgłasza ValueError w przypadku braku towaru lub zbyt małej ilości.
    """
    if n <= 0:
        raise ValueError("Ilość wydania musi być większa od zera.")
        
    df_copy = df.copy()
    nazwa_strip = nazwa.strip()
    
    maska = df_copy["nazwa"].str.lower() == nazwa_strip.lower()
    
    if not maska.any():
        raise ValueError(f"Błąd: Towar '{nazwa_strip}' nie istnieje w magazynie.")
        
    indeks = df_copy[maska].index[0]
    obecny_stan = int(df_copy.at[indeks, "liczba"])
    
    if obecny_stan < n:
        raise ValueError(f"Błąd: Brak wystarczającej ilości towaru '{df_copy.at[indeks, 'nazwa']}'. Dostępne: {obecny_stan}, żądane: {n}.")
        
    # Aktualizujemy stan
    df_copy.at[indeks, "liczba"] = obecny_stan - n
    return df_copy

def pobierz_statystyki(df: pd.DataFrame) -> dict:
    """
    Dodatkowa funkcja: zwraca słownik z podsumowaniem stanu magazynu.
    """
    razem_sztuk = int(df["liczba"].sum())
    unikalne_towary = int(df["nazwa"].nunique())
    towary_brakujace = int((df["liczba"] == 0).sum())
    
    return {
        "razem_sztuk": razem_sztuk,
        "unikalne_towary": unikalne_towary,
        "towary_brakujace": towary_brakujace
    }
