
import os
from dotenv import load_dotenv
from google import genai

# Carregar as variáveis do arquivo .env
load_dotenv()

# Obter a chave da API
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Chave de API não encontrada.")

# Criar a conexão com o Gemini
client = genai.Client(api_key=api_key)

# Enviar uma solicitação para a Inteligência Artificial
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explique o que é lógica de programação "
             "de forma simples, utilizando um exemplo cotidiano."
)

# Exibir a resposta
if response.text:
    print(response.text)
else:
    print("A IA não retornou uma resposta.")