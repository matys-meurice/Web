import streamlit as st
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()
PASSWORD = os.getenv("STREAMLIT_PASSWORD")  # tu contraseña segura

def calcular_coste(peso, tiempo, precio):
    coste_hora = tiempo * 0.15
    coste_material = (precio / 1000) * peso
    return coste_hora + coste_material

st.title("Calculadora de Impresiones 3D")

modo = st.radio("Modo:", ["Cliente", "Personal"])

peso = st.number_input("Peso (g)", min_value=0.0)
tiempo = st.number_input("Tiempo (h)", min_value=0.0)

if modo == "Cliente":
    if st.button("Calcular"):
        base = calcular_coste(peso, tiempo, 15)
        final = base * 2
        st.success(f"Precio final: {final:.2f} €")

if modo == "Personal":
    password_input = st.text_input("Contraseña", type="password")

    if password_input == PASSWORD:
        precio = st.number_input("Precio rollo (€/kg)", min_value=0.0)
        Interes = st.number_input("Interes personalizado (Opcional) %", min_value=0)

        if st.button("Calcular Personal"):
            base = calcular_coste(peso, tiempo, precio)

            st.write(f"Coste base: {base:.2f} €")
            st.write(f"150% → {(base*1.5):.2f} €")
            st.write(f"200% → {(base*2):.2f} €")
            st.write(f"300% → {(base*3):.2f} €")
            st.write(f"500% → {(base*5):.2f} €")

            if Interes > 0:
                personalizado = base * (1 + Interes/100)
                st.write(f"{Interes}% → {personalizado:.2f} €")
    elif password_input:
        st.error("Contraseña incorrecta")