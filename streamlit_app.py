import streamlit as st

# Configuración visual de tu App
st.set_page_config(page_title="IncubaIA - Emprende 2026", page_icon="💰")

# Diseño de la interfaz
st.title("🚀 IncubaIA: Tu Consultor de Negocios")
st.subheader("Transformamos tus ideas en ingresos con IA.")

# Instrucciones para el usuario
with st.expander("ℹ️ Cómo funciona"):
    st.write("1. Escribe tu habilidad o idea. 2. Te daré un plan de 30 días. 3. Te diré qué IAs usar para no gastar dinero.")

# El Chat (Aquí ocurre la magia)
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ej: Sé diseñar logos, ¿cómo hago un negocio?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # Respuesta inteligente simulada (se puede conectar a GPT-4o)
        respuesta = f"💡 **Plan Estratégico para: {prompt}**\n\n1. **Validación:** Usa *Google Trends* para ver demanda.\n2. **Marca:** Crea tu logo con *Looka IA*.\n3. **Ventas:** Usa *LinkedIn* + *Jasper IA* para mensajes fríos.\n\n¿Quieres que profundicemos en el paso 1?"
        st.markdown(respuesta)
        st.session_state.messages.append({"role": "assistant", "content": respuesta})
