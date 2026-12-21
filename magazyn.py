%%writefile magazyn.py
import pandas as pd
import random

def generuj_towary(seed=42) -> pd.DataFrame:
    """
    Generuje początkowy zestaw 6-8 towarów dla magazynu elektronicznego z bogatszymi danymi.
    Używa random.Random(seed) w celu zapewnienia powtarzalności.
    """
    rnd = random.Random(seed)
    towary_szablon = [
        {"nazwa": "Laptop ASUS ZenBook", "kategoria": "Komputery", "cena": 4500.00},
        {"nazwa": "Monitor Dell 27'", "kategoria": "Monitory", "cena": 1200.00},
        {"nazwa": "Mysz bezprzewodowa Logitech", "kategoria": "Akcesoria", "cena": 150.00},
        {"nazwa": "Klawiatura mechaniczna Keychron", "kategoria": "Akcesoria", "cena": 450.00},
        {"nazwa": "Słuchawki wygłuszające Sony", "kategoria": "Audio", "cena": 1100.00},
        {"nazwa": "Dysk SSD Kingston 1TB", "kategoria": "Podzespoły", "cena": 350.00},
        {"nazwa": "Karta graficzna RTX 4060", "kategoria": "Podzespoły", "cena": 1600.00}
    ]
    
    dane = []
    for t in towary_szablon:
        liczba = rnd.randint(5, 50)  # Losowa liczba sztuk
        dane.append({
            "nazwa": t["nazwa"],
            "kategoria": t["kategoria"],
            "liczba": liczba,
            "cena_jednostkowa (PLN)": t["cena"]
        })
        
    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int, kategoria: str = "Inne", cena: float = 100.0) -> pd.DataFrame:
    """
    Rejestruje przyjęcie towaru do magazynu.
    Zwraca nową kopię DataFrame z zachowaniem dodatkowych kolumn.
    """
    if n <= 0:
        raise ValueError("Ilość przyjęcia musi być większa od zera.")
    
    df_copy = df.copy()
    nazwa_strip = nazwa.strip()
    
    maska = df_copy["nazwa"].str.lower() == nazwa_strip.lower()
    
    if maska.any():
        indeks = df_copy[maska].index[0]
        nowa_wartosc = int(df_copy.at[indeks, "liczba"]) + n
        df_copy.at[indeks, "liczba"] = nowa_wartosc
    else:
        nowy_wiersz = pd.DataFrame([{
            "nazwa": nazwa_strip,
            "kategoria": kategoria,
            "liczba": n,
            "cena_jednostkowa (PLN)": cena
        }])
        df_copy = pd.concat([df_copy, nowy_wiersz], ignore_index=True)
        
    return df_copy

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Rejestruje wydanie towaru z magazynu.
    Zwraca nową kopię DataFrame.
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
        
    df_copy.at[indeks, "liczba"] = obecny_stan - n
    return df_copy

def pobierz_statystyki(df: pd.DataFrame) -> dict:
    """
    Zwraca słownik z podsumowaniem stanu magazynu, wliczając wartość całkowitą.
    """
    razem_sztuk = int(df["liczba"].sum())
    unikalne_towary = int(df["nazwa"].nunique())
    towary_brakujace = int((df["liczba"] == 0).sum())
    wartosc_magazynu = float((df["liczba"] * df["cena_jednostkowa (PLN)"]).sum())
    
    return {
        "razem_sztuk": razem_sztuk,
        "unikalne_towary": unikalne_towary,
        "towary_brakujace": towary_brakujace,
        "wartosc_magazynu": wartosc_magazynu
    }

