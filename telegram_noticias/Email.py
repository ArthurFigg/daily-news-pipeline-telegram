
import os
from dotenv import load_dotenv
from imap_tools import MailBox
from bs4 import BeautifulSoup

import Banco_De_Dados


load_dotenv()
email_usuario = os.getenv("EMAIL_USUARIO")
senha = os.getenv("EMAIL_SENHA")


REMETENTE_DAS_NOTICIAS = "newsletter@radarfin.com.br"



Banco_De_Dados.iniciar_banco()

print(f"Preparando para conectar como {email_usuario}...")

try:
    with MailBox("imap.gmail.com").login(email_usuario, senha) as mailbox:
        print("Conexão bem-sucedida!")

        criterio = f'(FROM "{REMETENTE_DAS_NOTICIAS}")'
        
        print(f"Buscando por TODOS os emails de '{REMETENTE_DAS_NOTICIAS}' para salvar no banco...")

        
        for msg in mailbox.fetch(criterio):
            print(f"\nProcessando email de {msg.date.strftime('%d/%m/%Y')} | Assunto: '{msg.subject}'")

            
            data_do_email = msg.date.strftime('%Y-%m-%d')

            if msg.html:
                soup = BeautifulSoup(msg.html, 'html.parser')
                manchetes = soup.find_all('h2')
                
                if not manchetes:
                    print("   -> Nenhuma manchete principal (h2) encontrada neste email.")
                    continue

                for manchete_tag in manchetes:
                    titulo = manchete_tag.get_text(strip=True)

                    if len(titulo.split()) < 3 or "interfone" in titulo.lower():
                        continue
                    
                    texto_da_noticia_parts = [titulo]
                    
                    elemento_atual = manchete_tag
                    while elemento_atual:
                        elemento_atual = elemento_atual.find_next()

                        if not elemento_atual or elemento_atual.name in ['h2', 'h6']:
                            break
                        
                        if elemento_atual.name in ['p', 'ul', 'li']:
                            texto_limpo = elemento_atual.get_text(separator='\n', strip=True)
                            if "compartilhe no whatsapp" not in texto_limpo.lower() and "imagem:" not in texto_limpo.lower():
                                texto_da_noticia_parts.append(texto_limpo)

                    corpo_completo = "\n\n".join(texto_da_noticia_parts)
                    
        
                    Banco_De_Dados.salvar_noticia(data_do_email, titulo, corpo_completo)

except Exception as e:
    print(f"\nOcorreu um erro durante o processo: {e}")
    print("   Verifique suas credenciais e a conexão com a internet.")
finally:
    print("\n\n--- Processo de Leitura e Arquivamento Finalizado ---")
    print("Todas as notícias novas foram salvas no banco de dados 'noticias.db'.")
