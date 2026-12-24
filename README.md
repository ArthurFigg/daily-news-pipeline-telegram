<picture>
  <source media="(max-width: 600px)" srcset="docs/capa-m.svg">
  <img src="docs/capa.svg" width="100%" alt="Daily News Pipeline: notícias da newsletter, direto no Telegram">
</picture>

O programa lê os e-mails de uma newsletter financeira, separa as notícias e guarda tudo num banco local. Depois, um **bot do Telegram** mostra e busca essas notícias.

`Python` · `python-telegram-bot` · `imap-tools` · `BeautifulSoup` · `SQLite` · `python-dotenv`

<p align="center">
  <img src="docs/mensagens.png" width="420" alt="Conversa com o bot respondendo ao comando /hoje com duas notícias">
</p>

<sub>Os textos saíram do código do projeto, a partir de um e-mail inventado. A imagem é uma representação, não uma captura do Telegram.</sub>

## O problema

A newsletter chega por e-mail, um dia depois do outro. Achar uma notícia antiga é abrir e-mail por e-mail. Aqui elas ficam num lugar só, com busca por palavra e por data.

## Como funciona

```mermaid
flowchart TD
    A["E-mail da newsletter"] --> B["Email.py lê via IMAP"]
    B --> C["Separa as notícias pelos títulos do HTML"]
    C --> D["SQLite, sem repetir notícia"]
    D --> E["bot_telegram.py"]
    E --> F["Telegram"]
    D --> G["consultar_noticia.py, no terminal"]
```

| Comando do bot | O que faz |
|---|---|
| `/start` | Mostra o menu |
| `/hoje` | Mostra as notícias da data mais recente |
| `/buscar [palavra]` | Busca no título e no texto |
| `/data AAAA-MM-DD` | Mostra as notícias de um dia |

## Decisões técnicas

| Decisão | Por quê |
|---|---|
| Notícias guardadas em SQLite | A busca não depende de abrir o e-mail de novo |
| Data e título não podem se repetir no banco | Dá para rodar a coleta várias vezes |
| Coleta e bot são programas separados | O bot só consulta o banco |
| Mensagens longas são divididas | O Telegram limita o tamanho de cada mensagem |
| Senhas e token no arquivo `.env` | Não ficam escritos no código |

## Como rodar

Precisa de Python, de um token de bot (criado no [@BotFather](https://t.me/BotFather)) e de uma [senha de app do Gmail](https://support.google.com/accounts/answer/185833).

```bash
git clone https://github.com/ArthurFigg/daily-news-pipeline-telegram.git
cd daily-news-pipeline-telegram
```

Crie um arquivo `.env` nessa pasta:

```env
TELEGRAM_BOT_TOKEN=seu_token_aqui
EMAIL_USUARIO=seu_email@gmail.com
EMAIL_SENHA=sua_senha_de_app_aqui
```

Crie o ambiente:

```bash
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Mac/Linux (use só a linha do seu sistema)
pip install python-telegram-bot imap-tools beautifulsoup4 python-dotenv
```

Entre na pasta do código, colete as notícias e suba o bot:

```bash
cd telegram_noticias
python Email.py
python bot_telegram.py
```

Rode os comandos de dentro de `telegram_noticias`, porque o banco é criado na pasta atual.

O remetente da newsletter está fixo em `Email.py`, na linha `REMETENTE_DAS_NOTICIAS`. A separação das notícias foi feita para o HTML dela.

## Testes

O projeto ainda não tem testes automatizados.

## Limites

- No `/hoje`, o cabeçalho mostra "Data desconhecida" no lugar da data.
- Listas podem aparecer repetidas no texto da notícia, como na imagem acima.
- Uma notícia longa com certo formato de parágrafos pode travar a divisão da mensagem.
- Símbolos como `*` e `_` soltos no texto podem fazer o Telegram recusar a mensagem.
- A coleta relê todos os e-mails do remetente a cada vez e os marca como lidos.
- A coleta é manual: não há agendamento.
- O bot responde a qualquer pessoa que o encontre.

---

<sub><a href="https://github.com/ArthurFigg">ver o perfil</a></sub>
