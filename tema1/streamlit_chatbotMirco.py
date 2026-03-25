import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
import streamlit as st
load_dotenv()
API_KEY =os.getenv("URL_GEMINI_API_KEY")
#CONFIGURAR LA PAGINA DE LA APLICACION
st.set_page_config(
    page_title="chatbot basico",
    page_icon = "🤖"
)
st.title('chat bot basico con lainchain')
st.markdown('este es un chatbot de ejemplo construido con lanchain y streamlit')

chat_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5, api_key=API_KEY)

# inicializar el historial de mensajes
if 'mensajes' not in st.session_state:
    st.session_state.mensajes = []
    
#mostrar mensjaes previos en al interfaz
    for msg in st.session_state.mensajes:
        if isinstance(msg, SystemMessage):
        #no muestro el mensaje por pantalla
            continue
        role = "assistant" if isinstance(msg, AIMessage) else "user"
    #dependiendo el rol si es assistant o user stremlit lo va pintar 
    
        with st.chat_message(role): #le dice a streamlit "voy a mostrar el mensaje de este tipo"
            st.markdown(msg.content)

#CUADRO DE ENTRADA DE TEXTO DE USUARIO 
pregunta = st.chat_input("Escribe tu mensaje:")

if pregunta:
    #mostrar inmediatamente el mensaje del usuario en la interfaz
   with st.chat_message("user"):
        st.markdown(pregunta)
    #vamos a guardar en la memoria sesion_state de stremlit
   st.session_state.mensajes.append(HumanMessage(content=pregunta))
    
    # GENERAR RESPUESTA USANDO EL MODELO DEL LENGUAJE
   respuesta = chat_model.invoke(st.session_state.mensajes)
    #le mando la lista de mensajes almacenados y dejo que el LLM los interprete
 
    #mostrar la respuesta en la interfaz
   with st.chat_message("assistant"):
    st.markdown(respuesta.content)
    
    st.session_state.mensajes.append(respuesta)

#SIDEBAR DE CONFIGURACION
with st.sidebar:
    st.header("configuracion")
    temperature=st.slider("temperatura",0.0,1.0,0.5,0.1)
    model_name=st.selectbox("modelo",["gemini-2.5-flash","gemini-3.0"])  