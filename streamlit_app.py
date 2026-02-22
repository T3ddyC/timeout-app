import streamlit as st
import time
import pandas as pd
from datetime import datetime

# --- CONFIGURATION LOOK NÉON ---
st.set_page_config(page_title="Time Out - Patrimoine", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #0e1117; }
    .neon-text {
        color: #ff00ff;
        text-shadow: 0 0 10px #ff00ff, 0 0 20px #ff00ff, 0 0 40px #ff00ff;
        font-family: 'Courier New', Courier, monospace;
        font-size: 60px;
        text-align: center;
        font-weight: bold;
        padding: 20px;
    }
    .gain-sec {
        color: #00ffff;
        text-shadow: 0 0 5px #00ffff;
        text-align: center;
        font-family: 'Courier New', Courier, monospace;
        font-size: 1.8em;
    }
    .label {
        color: white;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 3px;
        font-size: 0.8em;
        opacity: 0.7;
    }
    </style>
    """, unsafe_allow_html=True)

# --- CONNEXION AU GOOGLE SHEET ---
# Remplace l'URL ci-dessous par ton lien "Publier sur le web" (Format CSV)
URL_SHEET = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSXkaW-ScpJtCl2AY12FUPjcgGfqprdyomynk-OZ33QFR7ljmNqWDgqtuh_UJQmiodarK7tN3wNmKgy/pub?output=csv"

def get_gain_per_second():
    try:
        # Lecture du CSV
        df = pd.read_csv(URL_SHEET)
        # On va chercher la cellule D6 (index 4 pour la ligne 6, index 3 pour la colonne D)
        # Si ton tableau change, ajuste ces chiffres
        valeur_mensuelle = float(df.iloc[4, 1]) # Colonne B (Mensuel)
        return valeur_mensuelle / (30 * 24 * 3600)
    except Exception as e:
        # Valeur de secours basée sur tes 4 boîtes + Cachan si le lien bugue
        return 6198.75 / (30 * 24 * 3600)

# --- CHARGEMENT INITIAL ---
gain_par_seconde = get_gain_per_second()

st.markdown('<p class="label">Système de Patrimoine Live</p>', unsafe_allow_html=True)
st.markdown('<p class="neon-text" style="font-size: 30px; color: #00ffff; text-shadow: none;">TIME OUT</p>', unsafe_allow_html=True)

placeholder = st.empty()

# --- BOUCLE TEMPS RÉEL ---
while True:
    now = datetime.now()
    # Calcul des secondes écoulées depuis 00:00:00 ce matin
    seconds_since_midnight = (now - now.replace(hour=0, minute=0, second=0, microsecond=0)).total_seconds()
    
    # Calcul du montant accumulé
    accumule = seconds_since_midnight * gain_par_seconde
    
    with placeholder.container():
        st.markdown(f'<p class="label">Gain cumulé depuis minuit</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="neon-text">{accumule:,.4f} €</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="gain-sec">+{gain_par_seconde:,.5f} € / SEC</p>', unsafe_allow_html=True)
        
        # Petit bonus : gain par heure
        gain_heure = gain_par_seconde * 3600
        st.markdown(f'<p style="color:white; text-align:center; opacity:0.5;">Vitesse de croisière : {gain_heure:,.2f} € / heure</p>', unsafe_allow_html=True)
    
    # On rafraîchit toutes les 0.1 secondes pour la fluidité "Time Out"
    time.sleep(0.1)
