import numpy as np
from sentence_transformers import SentenceTransformer

# Instanciando o modelo globalmente para ser fácil de importar
# O 'paraphrase-multilingual-MiniLM-L12-v2' é muito bom para português e roda rápido no PC
modelo = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

def gerar_embeddings(textos):
    """
    Recebe uma lista de textos e retorna os vetores (embeddings)
    """
    print("Gerando embeddings (isso pode demorar um pouco...)")
    embeddings = modelo.encode(textos, show_progress_bar=True)
    return embeddings

def salvar_embeddings(embeddings, caminho):
    np.save(caminho, embeddings)
    
def carregar_embeddings(caminho):
    return np.load(caminho)
