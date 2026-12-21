%%writefile app.py
import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony
st.set_page_config(page_title="Zielony Magazyn Elektroniki", layout="centered")

# Padający śnieg
st.snow()

# Ciemnozielony motyw graficzny za pomocą CSS
st.markdown("""
    <style>
    .stApp {
        background-color: #0b2413;
        color: #e2f0d9;
    }
    h1, h2, h3, h4, h5, h6, label, p, .stMarkdown, div, span {
        color: #e2f0d9 !important;
    }
    div[data-testid="stForm"] {
        background-color: #143d20;
        border: 2px solid #2d6a4f;
        border-radius: 10px;
        padding: 20px;
    }
    input, select, .stSelectbox {
        background-color: #1a4d29 !important;
        color: #ffffff !important;
    }
    button[kind="primaryFormSubmit"] {
        background-color: #2d6a4f !important;
        color: #ffffff !important;
        border: 1px solid #40916c !important;
    }
    div[data-testid="stMetricValue"] {
        color: #52b788 !important;
    }
    /* Stylizacja tabeli DataFrame */
    div[data-testid="stDataFrame"] {
        background-color: #143d20;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌲 Zimowy Magazyn Elektroniki w Ciemnej Zieleni ❄️")

# Inicjalizacja stanu sesji
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji Magazynowych")
with st.form(key="operacja_magazynowa", clear_on_submit=False):
    nazwa_towaru = st.text_input("Nazwa towaru:")
    ilosc = st.number_input("Ilość (sztuki):", min_value=1, step=1, value=1)
    
    # Dodatkowe pola dla nowego towaru (jeśli go jeszcze nie ma)
    col_cat, col_prc = st.columns(2)
    with col_cat:
        kategoria_nowego = st.selectbox("Kategoria (dla nowego towaru):", ["Komputery", "Monitory", "Akcesoria", "Audio", "Podzespoły", "Inne"])
    with col_prc:
        cena_nowego = st.number_input("Cena jedn. PLN (dla nowego towaru):", min_value=1.0, step=10.0, value=100.0)
        
    rodzaj_operacji = st.selectbox("Wybierz operację:", ["Przyjęcie", "Wydanie"])
    potwierdz = st.form_submit_button(label="Wykonaj")

# Obsługa formularza
if potwierdz:
    if not nazwa_towaru.strip():
        st.error("Nazwa towaru nie może być pusta!")
    else:
        try:
            stany_magazynu = st.session_state["towary"]
            if rodzaj_operacji == "Przyjęcie":
                nowe_stany = magazyn.przyjecie(stany_magazynu, nazwa_towaru, ilosc, kategoria_nowego, cena_nowego)
                st.session_state["towary"] = nowe_stany
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru '{nazwa_towaru.strip()}'.")
            else:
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

# Podsumowanie i Analiza
st.subheader("📈 Podsumowanie i Statystyki")
statystyki = magazyn.pobierz_statystyki(st.session_state["towary"])

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Łączna ilość", statystyki["razem_sztuk"])
with col2:
    st.metric("Wycena (PLN)", f"{statystyki['wartosc_magazynu']:.2f}")
with col3:
    st.metric("Unikalne pozycje", statystyki["unikalne_towary"])
with col4:
    st.metric("Stany zerowe", statystyki["towary_brakujace"])

