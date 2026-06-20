import os
import logging
import requests
from dotenv import load_dotenv
from supabase import create_client, Client
# Configurações do log, para definir as mensagens que vão aparecer
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)
logger = logging.getLogger(__name__)
#Carregar as variáveis de ambiente do .env
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")


#Definindo a quantidade máxima de contatos para o envio das mensagens
LIMITE_CONTATOS = 3 

def validar_variaveis_ambiente():
    """Confere se todas as variáveis necessárias foram carregadas do .env"""
    obrigatorias = {
        "SUPABASE_URL": SUPABASE_URL,
        "SUPABASE_KEY": SUPABASE_KEY,
        "ZAPI_INSTANCE_ID": ZAPI_INSTANCE_ID,
        "ZAPI_TOKEN": ZAPI_TOKEN,
        "ZAPI_CLIENT_TOKEN": ZAPI_CLIENT_TOKEN,

 }
    faltando = [nome for nome, valor in obrigatorias.items() if not valor]
    if faltando:
        raise EnvironmentError(
             f"Variáveis de ambiente faltrando no .env  {', '.join(faltando)}"
    )

def buscar_contatos(supabase: Client, limite: int):
        """Buscar o limite de contatos cadastrados na tabela 'contatos' do Supabase"""
        logger.info("Buscando contatos no Supabase. . .")
        resposta = (
             supabase.table("contatos")
             .select("nome_contato, telefone")
             .limit(limite)
             .execute() 
        )
        contatos = resposta.data
        logger.info("Encontrados %d contato(s).", len(contatos))
        return contatos

def enviar_mensagem_zapi(telefone: str, nome_contato: str):
     """Enviar uma mensagem pelo Z-API para o telefone informado"""
     url = (
          f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}"
          f"/token/{ZAPI_TOKEN}/send-text"
     )
     headers = {
          "Content-Type": "application/json",
          "Client-Token": ZAPI_CLIENT_TOKEN,
     }
     payload = {
          "phone": telefone,
          "message": f"Olá, {nome_contato} tudo bem com você?",
     }


     resposta = requests.post(url, json=payload, headers=headers, timeout=15)
     resposta.raise_for_status()
     return resposta.json()

def main():
     validar_variaveis_ambiente()

     supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
     contatos = buscar_contatos(supabase, LIMITE_CONTATOS)

     if not contatos:
          logger.warning("Nenhum contato encontrado na tabela 'contatos'. Encerrando.")
          return
     
     sucesso = 0
     falha = 0

     for contato in contatos:
          nome = contato.get("nome_contato")
          telefone = contato.get("telefone")

          if not nome or not telefone:
               logger.warning("Contato com dado faltando, pulando: %s, contato")
               falha += 1
               continue
          
          try:
               enviar_mensagem_zapi(telefone, nome)
               logger.info("Mensagem enviada com sucesso para %s (%s).", nome, telefone)
               sucesso += 1

          except requests.exceptions.RequestException as erro:
               logger.error("Falha ao enviar mensagem para %s (%s)", nome, telefone, erro)
               falha += 1

    
    
    
    
     logger.info("Finalizado. Sucesso: %d | Falhas: %d", sucesso, falha)
    
    
if __name__ == "__main__":
          main()

          
