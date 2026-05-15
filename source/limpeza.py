import re
from bs4 import BeautifulSoup

def limpar_texto(texto_bruto):
    # Usar BeautifulSoup para tirar as tags HTML
    soup = BeautifulSoup(texto_bruto, "html.parser")
    texto = soup.get_text(separator=" ")
    
    # Tira quebras de linha e espaços extras
    texto = texto.replace('\n', ' ')
    texto = re.sub(r'\s+', ' ', texto)
    
    # Remove textos genéricos que aparecem no final de algumas notícias
    padroes_lixo = [
        r'(?i)leia o comunicado completo em\s+www\.bcb\.gov\.br',
        r'(?i)dados completos disponíveis em\s+ibge\.gov\.br\s*\.',
        r'(?i)acesse a pnad contínua completa',
        r'(?i)veja a cotação completa em\s+bcb\s*-\s*histórico de cotações',
        r'(?i)para acessar o relatório completo, visite o portal fgv ibre\s*\.',
        r'(?i)fonte:\s*mdic\s*[—-]\s*www\.gov\.br/mdic'
    ]
    
    for padrao in padroes_lixo:
        texto = re.sub(padrao, '', texto)
        
    # Remove timestamps e metadados de publicação do início do texto
    # Ex: "Publicado em: 02/08/2023 às 20h15", "23/08/2023 - 18h45  Mercados", etc.
    padrao_data = r'(?i)^(?:publicado em:?\s*)?\d{2}/\d{2}/\d{4}(?:\s*(?:às\s*\d{2}h\d{2}|-\s*\d{2}h\d{2}\s*\|\s*mercados|—\s*nota à imprensa|—\s*fgv ibre))?\s*'
    texto = re.sub(padrao_data, '', texto)
    
    texto = texto.strip()
    
    return texto

def processar_noticias(noticias_brutas):
    noticias_limpas = []
    
    for noticia in noticias_brutas:
        texto_limpo = limpar_texto(noticia["texto"])
        
        # Filtra artigos muito pequenos ou vazios (ex: "Nota curta: Selic.")
        if len(texto_limpo) > 50:
            nova_noticia = {
                "id": noticia["id"],
                "titulo": noticia["titulo"],
                "texto": texto_limpo,
                "data": noticia["data"],
                "fonte": noticia["fonte"]
            }
            noticias_limpas.append(nova_noticia)
            
    return noticias_limpas
