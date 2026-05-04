import streamlit as st

# Función principal para manejar las conversiones matemáticas
def convertir_temperatura(valor, origen, destino):
    # Si la unidad de origen y destino son iguales, retornar el mismo valor
    if origen == destino:
        return valor
    
    # Primero, convertimos el valor de origen a Celsius como punto intermedio
    if origen == "Celsius":
        celsius = valor
    elif origen == "Fahrenheit":
        celsius = (valor - 32) * 5.0 / 9.0
    elif origen == "Kelvin":
        celsius = valor - 273.15
        
    # Luego, convertimos de Celsius a la unidad de destino
    if destino == "Celsius":
        return celsius
    elif destino == "Fahrenheit":
        return (celsius * 9.0 / 5.0) + 32
    elif destino == "Kelvin":
        return celsius + 273.15

# Configuración de la página de Streamlit
st.set_page_config(page_title="Convertidor de Temperatura", page_icon="🌡️", layout="centered")

# Título y descripción
st.title("🌡️ Convertidor de Temperaturas")
st.write("Ingresa un valor y selecciona las unidades para realizar la conversión.")

# Creación de dos columnas para una mejor organización visual
col1, col2 = st.columns(2)

unidades = ["Celsius", "Fahrenheit", "Kelvin"]

with col1:
    # Selector de unidad de origen y campo numérico para el valor
    origen = st.selectbox("Convertir de:", unidades)
    valor = st.number_input(f"Introduce la temperatura en {origen}:", value=0.0, format="%.2f")

with col2:
    # Selector de unidad de destino
    destino = st.selectbox("Convertir a:", unidades)
    
# Añadimos un poco de espacio
st.write("")

# Botón para ejecutar la conversión
if st.button("Calcular conversión", type="primary"):
    # Validación especial para el cero absoluto en Kelvin
    if origen == "Kelvin" and valor < 0:
        st.error("Error: La temperatura en Kelvin no puede ser menor a 0 (Cero Absoluto).")
    elif origen == "Celsius" and valor < -273.15:
        st.error("Error: La temperatura en Celsius no puede ser menor a -273.15°C (Cero Absoluto).")
    elif origen == "Fahrenheit" and valor < -459.67:
        st.error("Error: La temperatura en Fahrenheit no puede ser menor a -459.67°F (Cero Absoluto).")
    else:
        # Calcular y mostrar el resultado
        resultado = convertir_temperatura(valor, origen, destino)
        st.success(f"### {valor:.2f} {origen} = {resultado:.2f} {destino}")