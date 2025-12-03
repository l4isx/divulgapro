import streamlit as st
# Importando as partes modulares da pasta 'interface'
from interface.tab_whatsapp import renderizar_aba_whatsapp
from interface.tab_links import renderizar_aba_links
from interface.tab_config import renderizar_aba_config

# Configuração Global
st.set_page_config(page_title="Bot Shopee", layout="wide")
st.title("🤖 Painel de Controle - Achei Barto")

# Criação das Abas
tab1, tab2, tab3 = st.tabs(["📱 Conexão", "📦 Links", "⚙️ Configurações"])

with tab1:
    renderizar_aba_whatsapp()  # Chama o código que está no outro arquivo

with tab2:
    renderizar_aba_links()     # Se der erro aqui, a aba 1 e 3 continuam funcionando

with tab3:
    renderizar_aba_config()
