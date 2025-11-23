
import os
import logging
from dotenv import load_dotenv
import Banco_De_Dados  # Importa o nosso módulo de banco de dados
from telegram import Update, ForceReply
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

import textwrap
from datetime import datetime


logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


TELEGRAM_MAX_MSG_LENGTH = 4000


async def send_long_message(update: Update, text: str):
 
    if len(text) <= TELEGRAM_MAX_MSG_LENGTH:

        await update.message.reply_markdown(text)
        return


    parts = []
    while len(text) > 0:
        if len(text) <= TELEGRAM_MAX_MSG_LENGTH:
            parts.append(text)
            break
        
     
        break_point = text.rfind('\n\n', 0, TELEGRAM_MAX_MSG_LENGTH)
        

        if break_point == -1:
            break_point = text.rfind('\n', 0, TELEGRAM_MAX_MSG_LENGTH)
            

        if break_point == -1:
            break_point = TELEGRAM_MAX_MSG_LENGTH
            
        parts.append(text[:break_point])
        text = text[break_point:] # O resto do texto

  
    for part in parts:
        if part.strip(): # Evita enviar mensagens vazias
            await update.message.reply_markdown(part)



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Envia uma mensagem de boas-vindas quando o comando /start é emitido."""
    user = update.effective_user
    await update.message.reply_html(
        f"Olá {user.mention_html()}! 👋\n\nSou o seu bot de notícias Daily Fin.\n"
        "Use os seguintes comandos:\n"
        "📅 /hoje - Mostra as notícias mais recentes.\n"
        "🔎 /buscar [palavra] - Busca notícias por palavra-chave.\n"
        "🗓️ /data [AAAA-MM-DD] - Busca notícias por data específica.",
        reply_markup=ForceReply(selective=True),
    )

async def hoje(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
   
    logger.info("Comando /hoje recebido.")
    await update.message.reply_text("Buscando as notícias mais recentes... ⏳")
    try:
        noticias = Banco_De_Dados.buscar_ultimas_noticias()
        if not noticias:
            await update.message.reply_text("Nenhuma notícia encontrada no banco de dados ainda.")
            return

        data_noticia = noticias[0].get('data_email', 'Data desconhecida')
        await update.message.reply_markdown(f" *Notícias Mais Recentes ({data_noticia})*")

        for i, noticia in enumerate(noticias, 1):
            titulo_formatado = f"\n--- (Notícia {i} de {len(noticias)}) ---\n\n*{noticia['titulo']}*"
            await update.message.reply_markdown(titulo_formatado)
            

            await send_long_message(update, noticia['corpo'])

        
        await update.message.reply_text("Busca concluída! \nDigite /start para ver o menu novamente.")

    except Exception as e:
        logger.error(f"Erro ao buscar últimas notícias: {e}")
        await update.message.reply_text("Desculpe, ocorreu um erro ao buscar as notícias.")

async def buscar(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    palavra_chave = " ".join(context.args)
    logger.info(f"Comando /buscar recebido com palavra: {palavra_chave}")

    if not palavra_chave:
        await update.message.reply_text("Por favor, digite a palavra-chave após o comando.\nExemplo: `/buscar inflação`")
        return

    await update.message.reply_text(f"Buscando notícias com a palavra '{palavra_chave}'... ⏳")
    try:
        noticias = Banco_De_Dados.buscar_noticias_por_palavra_chave(palavra_chave)
        if not noticias:
            await update.message.reply_text(f"Nenhuma notícia encontrada contendo '{palavra_chave}'.")
            return

        await update.message.reply_markdown(f" *Resultados para '{palavra_chave}'* ({len(noticias)} encontrados)")
        
        for i, noticia in enumerate(noticias, 1):
            titulo_formatado = f"\n--- (Notícia {i} de {len(noticias)}) ---\n\n*{noticia['data_email']} - {noticia['titulo']}*"
            await update.message.reply_markdown(titulo_formatado)
            
 
            await send_long_message(update, noticia['corpo'])
            
      
        await update.message.reply_text("Busca concluída! ✅\nDigite /start para ver o menu novamente.")

    except Exception as e:
        logger.error(f"Erro ao buscar por palavra-chave: {e}")
        await update.message.reply_text("Desculpe, ocorreu um erro ao buscar as notícias.")

async def data(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Busca notícias por data específica."""
    data_str = " ".join(context.args)
    logger.info(f"Comando /data recebido com data: {data_str}")

    try:
        datetime.strptime(data_str, '%Y-%m-%d')
    except ValueError:
        await update.message.reply_text("Formato de data inválido. Use AAAA-MM-DD.\nExemplo: `/data 2025-10-28`")
        return

    await update.message.reply_text(f"Buscando notícias da data {data_str}... ⏳")
    try:
        noticias = Banco_De_Dados.buscar_noticias_por_data(data_str)
        if not noticias:
            await update.message.reply_text(f"Nenhuma notícia encontrada para a data {data_str}.")
            return

        await update.message.reply_markdown(f" *Notícias de {data_str}*")

        for i, noticia in enumerate(noticias, 1):
            titulo_formatado = f"\n--- (Notícia {i} de {len(noticias)}) ---\n\n*{noticia['titulo']}*"
            await update.message.reply_markdown(titulo_formatado)
            
           
            await send_long_message(update, noticia['corpo'])

       
        await update.message.reply_text("Busca concluída! \nDigite /start para ver o menu novamente.")

    except Exception as e:
        logger.error(f"Erro ao buscar por data: {e}")
        await update.message.reply_text("Desculpe, ocorreu um erro ao buscar as notícias.")

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    await update.message.reply_text("Desculpe, não entendi esse comando. Use /start para ver os comandos disponíveis.")



def main() -> None:
    """Inicia o bot do Telegram."""
    if not TELEGRAM_TOKEN:
        logger.error("Token do Telegram não encontrado! Verifique o ficheiro .env.")
        return

    application = Application.builder().token(TELEGRAM_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("hoje", hoje))
    application.add_handler(CommandHandler("buscar", buscar))
    application.add_handler(CommandHandler("data", data))

    application.add_handler(MessageHandler(filters.COMMAND, unknown))

    logger.info("Bot iniciado. Pressione Ctrl+C para parar.")
    application.run_polling()

if __name__ == '__main__':
    main()