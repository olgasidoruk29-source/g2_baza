
import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony
st.set_page_config(page_title="Magazyn Elektroniki", layout="centered")
st.title("📦 System Zarządzania Magazynem Elektroniki")

# Inicjalizacja stanu sesji (wykonywana tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji Magazynowych")
with st.form(key="operacja_magazynowa", clear_on_submit=False):
    # Pobieramy listę unikalnych nazw do podpowiedzi, ale pozwalamy wpisać nowy towar
    nazwa_towaru = st.text_input("Nazwa towaru:")
    ilosc = st.number_input("Ilość (sztuki):", min_value=1, step=1, value=1)
    rodzaj_operacji = st.selectbox("Wybierz operację:", ["Przyjęcie", "Wydanie"])
    
    potwierdz = st.form_submit_button(label="Wykonaj")

# Obsługa zatwierdzenia formularza
if potwierdz:
    if not nazwa_towaru.strip():
        st.error("Nazwa towaru nie może być pusta!")
    else:
        try:
            stany_magazynu = st.session_state["towary"]
            if rodzaj_operacji == "Przyjęcie":
                nowe_stany = magazyn.przyjecie(stany_magazynu, nazwa_towaru, ilosc)
                st.session_state["towary"] = nowe_stany
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru '{nazwa_towaru.strip()}'.")
            else:  # Wydanie
                nowe_stany = magazyn.wydanie(stany_magazynu, nazwa_towaru, ilosc)
                st.session_state["towary"] = nowe_stany
                st.success(f"Pomyślnie wydano {ilosc} szt. towaru '{nazwa_towaru.strip()}'.")
        except ValueError as e:
            st.error(str(e))

# Wizualizacja aktualnego stanu magazynu
st.subheader("📊 Aktualny Stan Magazynu")
st.dataframe(
    st.session_state["towary"],
    use_container_width=True,
    hide_index=True
)

# Dodatkowa funkcja z tabeli: Raport / Statystyki
st.subheader("📈 Podsumowanie i Analiza")
statystyki = magazyn.pobierz_statystyki(st.session_state["towary"])

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Łączna liczba urządzeń", statystyki["razem_sztuk"])
with col2:
    st.metric("Unikalne pozycje", statystyki["unikalne_towary"])
with col3:
    st.metric("Towary o stanie zero", statystyki["towary_brakujace"])
