from supabase import create_client
import os
import requests
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE = os.getenv("ZAPI_INSTANCE")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
CLIENT_TOKEN = os.getenv("CLIENT_TOKEN")

# Validação das variáveis obrigatórias
REQUIRED_ENV = {
    "SUPABASE_URL": SUPABASE_URL,
    "SUPABASE_KEY": SUPABASE_KEY,
    "ZAPI_INSTANCE": ZAPI_INSTANCE,
    "ZAPI_TOKEN": ZAPI_TOKEN,
    "CLIENT_TOKEN": CLIENT_TOKEN
}

missing_vars = [k for k, v in REQUIRED_ENV.items() if not v]
if missing_vars:
    raise EnvironmentError(f"⚠ Variáveis de ambiente faltando: {', '.join(missing_vars)}")

# Conexão com Supabase
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def enviar_mensagem(telefone: str, mensagem: str):
    """Envia mensagem para um número via Z-API."""
    if not telefone or len(telefone) < 10:
        print(f"⚠ Telefone inválido: {telefone}")
        return

    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE}/token/{ZAPI_TOKEN}/send-text"
    payload = {"phone": telefone, "message": mensagem}
    headers = {"Client-Token": CLIENT_TOKEN}

    print(f"📤 Enviando para {telefone} -> {mensagem}")

    try:
        r = requests.post(url, json=payload, headers=headers, timeout=10)
        if r.status_code == 200:
            print(f"✅ Enviado para {telefone}")
        else:
            print(f"❌ Erro {r.status_code} ao enviar para {telefone}")
            print(f"Resposta da API: {r.text}")
    except requests.RequestException as e:
        print(f"❌ Erro de conexão ao enviar para {telefone}: {e}")


def main():
    print("🔍 Iniciando consulta ao banco...")
    try:
        contatos = supabase.table("contatos").select("*").limit(2).execute().data
    except Exception as e:
        print(f"❌ Erro ao consultar banco: {e}")
        return

    print(f"📋 Contatos encontrados: {len(contatos) if contatos else 0}")
    if not contatos:
        print("⚠ Nenhum contato encontrado no banco.")
        return

    for contato in contatos:
        telefone = contato.get("telefone", "").strip()
        nome = contato.get("nome", "Cliente")
        mensagem = f"Olá {nome}, Tudo bem com você?"
        enviar_mensagem(telefone, mensagem)


if __name__ == "__main__":
    main()
