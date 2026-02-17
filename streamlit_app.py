import streamlit as st

# Configuración de tu aplicación
st.set_page_config(page_title="IncubaIA", page_icon="🚀")

st.title("🚀 IncubaIA: Tu Consultor de Negocios")
st.subheader("Transformamos tu talento en un negocio real.")

# Entrada del usuario
habilidad = st.text_input("¿Qué habilidad tienes o qué quieres vender?")

if habilidad:
    st.success(f"¡Excelente! Para emprender con '{habilidad}', el primer paso es definir tu cliente ideal.")
    st.write("---")
    st.info("💡 Consejo de IA: Usa 'DALL-E' para crear tu primer logo gratis.")
