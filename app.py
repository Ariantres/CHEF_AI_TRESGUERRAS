import streamlit as st
import requests

API_KEY = "TU_API_KEY_OPENROUTER"

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer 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",
    "Content-Type": "application/json"
}

st.set_page_config(page_title="EcoChef AI", page_icon="🍳")

st.title("🍳 EcoChef AI")
st.write("Ingresá los ingredientes que tenés en tu heladera")

ingredientes = st.text_input("Ej: pollo, arroz, tomate")

if st.button("Generar receta"):
    if ingredientes:

        prompt = f"""
Actúa como un chef profesional experto en cocina de aprovechamiento.
Ingredientes: {ingredientes}.
Genera receta paso a paso con tiempos y reemplazos.
"""

        data = {
            "model": "openrouter/auto",  # usa modelo gratis disponible
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        try:
            response = requests.post(url, headers=headers, json=data)
            result = response.json()

            receta = result["choices"][0]["message"]["content"]
            st.write(receta)

        except Exception as e:
            st.error("Error al generar receta")
            st.write(result)

    else:
        st.warning("Por favor ingresá ingredientes")