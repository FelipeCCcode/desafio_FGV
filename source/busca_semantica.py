import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from source.embeddings import modelo

def buscar_artigos(query, noticias, embeddings, top_k=3):
    # 1. Transforma o texto pesquisado (query) em vetor
    query_vetor = modelo.encode([query])
    
    # 2. Calcula a similaridade entre a query e todas as notícias
    similaridades = cosine_similarity(query_vetor, embeddings)[0]
    
    #Pega os índices das notícias com maior score
    # argsort ordena do menor pro maior, então o [::-1] inverte
    indices_top = np.argsort(similaridades)[::-1][:top_k]
    
    # 4. Monta a lista com os resultados finais
    resultados = []
    for i in indices_top:
        noticia = noticias[i]
        
        resultado = {
            "titulo": noticia["titulo"],
            "score": similaridades[i],
            "trecho": noticia["texto"][:150] + "...", # pega só o comecinho
            "data": noticia["data"],
            "fonte": noticia["fonte"]
        }
        resultados.append(resultado)
        
    return resultados
