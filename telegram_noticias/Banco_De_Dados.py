import sqlite3
import os


NOME_BANCO_DE_DADOS = "noticias.db"

def iniciar_banco():
    """
    Cria o banco de dados e a tabela 'noticias' se eles não existirem.
    """
    conexao = sqlite3.connect(NOME_BANCO_DE_DADOS)
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS noticias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data_email TEXT NOT NULL,
            titulo TEXT NOT NULL,
            corpo TEXT NOT NULL,
            UNIQUE(data_email, titulo) 
        )
    """)
    conexao.commit()
    conexao.close()

def salvar_noticia(data_email, titulo, corpo):
    """
    Salva uma única notícia no banco de dados, ignorando duplicatas.
    """
    try:
        conexao = sqlite3.connect(NOME_BANCO_DE_DADOS)
        cursor = conexao.cursor()
        cursor.execute("""
            INSERT OR IGNORE INTO noticias (data_email, titulo, corpo) 
            VALUES (?, ?, ?)
        """, (data_email, titulo, corpo))
        conexao.commit()
        if cursor.rowcount > 0:
            print(f"   -> Notícia nova salva: '{titulo}'")
        else:
            print(f"   -> Notícia repetida ignorada: '{titulo}'")
    except sqlite3.Error as e:
        print(f"Erro ao salvar no banco de dados: {e}")
    finally:
        if conexao:
            conexao.close()


def buscar_noticias_por_data(data_str):
    """
    Busca todas as notícias de uma data específica.
    Formato da data esperado: 'AAAA-MM-DD'.
    Retorna uma lista de notícias, onde cada notícia é um dicionário.
    """
    try:
        conexao = sqlite3.connect(NOME_BANCO_DE_DADOS)

        conexao.row_factory = sqlite3.Row 
        cursor = conexao.cursor()
        
        cursor.execute("SELECT titulo, corpo FROM noticias WHERE data_email = ?", (data_str,))
        
        resultados = cursor.fetchall()
       
        return [dict(row) for row in resultados]
    except sqlite3.Error as e:
        print(f"Erro ao buscar por data: {e}")
        return [] 
    finally:
        if conexao:
            conexao.close()

def buscar_noticias_por_palavra_chave(keyword):
    """
    Busca notícias que contenham a palavra-chave no título ou no corpo.
    Retorna uma lista de notícias (com data, título e corpo).
    """
    try:
        conexao = sqlite3.connect(NOME_BANCO_DE_DADOS)
        conexao.row_factory = sqlite3.Row
        cursor = conexao.cursor()
        
       
        termo_de_busca = f"%{keyword}%"
        
        cursor.execute("""
            SELECT data_email, titulo, corpo FROM noticias 
            WHERE titulo LIKE ? OR corpo LIKE ?
        """, (termo_de_busca, termo_de_busca))
        
        resultados = cursor.fetchall()
        return [dict(row) for row in resultados]
    except sqlite3.Error as e:
        print(f"Erro ao buscar por palavra-chave: {e}")
        return []
    finally:
        if conexao:
            conexao.close()

def buscar_ultimas_noticias():
    """
    Encontra a data mais recente no banco e retorna todas as notícias daquele dia.
    """
    try:
        conexao = sqlite3.connect(NOME_BANCO_DE_DADOS)
        cursor = conexao.cursor()
        
        
        cursor.execute("SELECT MAX(data_email) FROM noticias")
        resultado = cursor.fetchone()
        
        if resultado and resultado[0]:
            ultima_data = resultado[0]
           
            return buscar_noticias_por_data(ultima_data)
        else:
            return [] 
            
    except sqlite3.Error as e:
        print(f"Erro ao buscar últimas notícias: {e}")
        return []
    finally:
        if conexao:
            conexao.close()
