import streamlit as st

st.title("Conversor de temperatura")

modo = st.radio("Convertir de:", ["Celcius a Fahrenheit", "Fahrenheit a Celcius"])
valor = st.number_input("valor")

if modo == "Celcius a Fahrenheit":
    resultado = valor * 9 / 5 + 32
    st.write(f"{valor} °C son {round(resultado, 2)} °F")
else:
    resultado = (valor -32) * 5 / 9
    st.write(f"{valor} °F son {round(resultado, 2)} °C")

