# LangChain - Streamlit Chatbot

Aplicación de ejemplo: un chatbot en `Streamlit` usando `LangChain` y el modelo de Google Gemini.

## Requisitos

- Python 3.10+ (recomendado)
- Cuenta/API key de Google Gemini

## Configuración

Crea un archivo `.env` en la raíz del proyecto con esta variable de entorno:

```env
URL_GEMINI_API_KEY=TU_API_KEY_AQUI
```

El script carga esta variable usando `python-dotenv`.

## Ejecución

En la raíz del proyecto instala dependencias y ejecuta:

```bash
pip install streamlit python-dotenv langchain-google-genai langchain-core
streamlit run tema1/streamlit_chatbotMirco.py
```

## Notas

- En la barra lateral puedes ajustar `temperature` y el modelo (por defecto `gemini-2.5-flash`).
