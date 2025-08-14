from supabase import create_client
import os
import requests
from dotenv import load_dotenv

load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
zapi_instance = os.getenv("ZAPI_INSTANCE")
zapi_token = os.getenv("ZAPI_TOKEN")
client_token = os.getenv("CLIENT_TOKEN")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def enviar_mensagem(telefone, mensagem):
    
    
    url = f"https://api.z-api.io/instances/{zapi_instance}/token/{zapi_token}/send-text"
    
    
    payload = {"phone": telefone, "message": mensagem}
    
        #token do cliente
    headers = {
        
        "Client-Token": client_token 
    }

    print(f"📤 Enviando para {telefone} -> {mensagem}")

    try:
        r = requests.post(url, json=payload, headers=headers)
        if r.status_code != 200:
            print(f"❌ Erro {r.status_code} ao enviar para {telefone}")
            print(f"Resposta da API: {r.text}")
        else:
            print(f"✅ Enviado para {telefone}")
    except requests.RequestException as e:
        print(f"❌ Erro de conexão ao enviar para {telefone}: {e}")

def main():
    print("Iniciando consulta ao banco...")
    contatos = supabase.table("contatos").select("*").limit(2).execute().data
    print(f"Contatos encontrados: {len(contatos) if contatos else 0}")
    print(contatos)

    if not contatos:
        print("⚠ Nenhum contato encontrado no banco.")
        return

    for contato in contatos:
        telefone = contato["telefone"].strip()
        mensagem = f"Olá, {contato['nome']}! Olá, Tudo bem com Você ?."
        print(f"Preparando para enviar mensagem para {telefone}")
        enviar_mensagem(telefone, mensagem)

if __name__ == "__main__":
    main()
