markdown# Daily News Pipeline — Telegram Bot

Pipeline automatizado que coleta newsletters financeiras por email,
extrai as notícias, armazena em banco de dados local e as disponibiliza
via bot do Telegram.

## Sobre

O sistema lê emails de uma newsletter financeira via IMAP, faz o parse
do HTML para extrair títulos e corpo das notícias, salva tudo no SQLite
ignorando duplicatas, e expõe os dados por meio de um bot do Telegram
com comandos de busca.

## Tecnologias

- Python
- python-telegram-bot
- imap-tools (leitura de emails via IMAP)
- BeautifulSoup (parse de HTML)
- SQLite
- python-dotenv (variáveis de ambiente)

## Como funciona
Email (newsletter) → Email.py → SQLite → bot_telegram.py → Telegram

1. `Email.py` conecta ao Gmail via IMAP, busca emails do remetente
   configurado e extrai as notícias do HTML
2. `Banco_De_Dados.py` persiste as notícias no SQLite, ignorando duplicatas
3. `bot_telegram.py` sobe o bot e responde comandos consultando o banco
4. `consultar_noticia.py` permite consultar as notícias direto pelo terminal

## Comandos do bot

| Comando | Descrição |
|---------|-----------|
| `/start` | Exibe o menu de comandos |
| `/hoje` | Mostra as notícias mais recentes |
| `/buscar [palavra]` | Busca notícias por palavra-chave |
| `/data [AAAA-MM-DD]` | Busca notícias de uma data específica |

## Como rodar

Crie um arquivo `.env` na raiz do projeto:
TELEGRAM_BOT_TOKEN=seu_token_aqui
EMAIL_USUARIO=seu_email@gmail.com
EMAIL_SENHA=sua_senha_de_app_aqui

```bash
git clone https://github.com/ArthurFigg/daily-news-pipeline-telegram.git
cd daily-news-pipeline-telegram/telegram_noticias

python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

pip install python-telegram-bot imap-tools beautifulsoup4 python-dotenv

# Primeiro, colete as notícias do email:
python Email.py

# Depois, suba o bot:
python bot_telegram.py
```

## Aprendizados

- Leitura de emails via protocolo IMAP com imap-tools
- Parse de HTML de newsletters com BeautifulSoup
- Pipeline de dados: coleta → transformação → persistência → consumo
- Criação de bot funcional com python-telegram-bot
- Uso de variáveis de ambiente com dotenv para proteger credenciais
