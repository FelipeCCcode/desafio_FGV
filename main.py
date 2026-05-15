import os
from source.utils import carregar_json, salvar_json
from source.limpeza import processar_noticias
from source.embeddings import gerar_embeddings, salvar_embeddings, carregar_embeddings
from source.busca_semantica import buscar_artigos

def main():
    
    noticias_brutas = carregar_json("dados/noticias_brutas.json")
    noticias_limpas = processar_noticias(noticias_brutas)
    salvar_json(noticias_limpas, "dados/noticias_limpas.json")
    print(f"Limpeza concluída! Temos {len(noticias_limpas)} notícias válidas.")
    
    print("\n[2] Preparando o modelo e os embeddings...")
    caminho_embeddings = "dados/embeddings.npy"
    
    # Se o arquivo já existir, a gente só carrega (pra não demorar)
    if os.path.exists(caminho_embeddings):
        embeddings = carregar_embeddings(caminho_embeddings)
        print("Embeddings carregados do arquivo salvo!")
    else:
        # Pega só os textos pra mandar pro modelo
        textos = []
        for noticia in noticias_limpas:
            textos.append(noticia["texto"])
            
        embeddings = gerar_embeddings(textos)
        salvar_embeddings(embeddings, caminho_embeddings)
        print("Embeddings gerados e salvos com sucesso!")
        
    # Etapa 3.1: Busca Semântica
    print("\n[3] Testando a busca semântica...")
    
    # Consultas que o desafio pediu para testar
    consultas = [
        "mudanças na taxa de juros",
        "mercado de trabalho e desemprego",
        "inflação e preços ao consumidor"
    ]
    
    for query in consultas:
        print(f"\n---> Buscando por: '{query}'")
        resultados = buscar_artigos(query, noticias_limpas, embeddings, top_k=2)
        
        for i, res in enumerate(resultados):
            print(f"Resultado {i+1} (Score: {res['score']:.2f})")
            print(f"Título: {res['titulo']}")
            print(f"Data: {res['data']} | Fonte: {res['fonte']}")
            print(f"Trecho: {res['trecho']}\n")

    # Etapa 3.2: Busca Livre Interativa
    print("\n" + "="*50)
    print("BUSCA SEMÂNTICA LIVRE")
    print("Digite qualquer coisa que você quiser buscar nas notícias.")
    print("Digite 'sair' para encerrar o programa.")
    print("="*50)
    
    while True:

        query_livre = input("\nDigite sua busca: ")
        if query_livre.strip().lower() == 'sair':
            print("Saindo do motor de busca...")
            break
                
        if not query_livre.strip():
            continue
                
        resultados_livres = buscar_artigos(query_livre, noticias_limpas, embeddings, top_k=3)
            
        for i, res in enumerate(resultados_livres):
            print(f"  [{i+1}] (Score: {res['score']:.2f}) {res['titulo']}")
                
        

if __name__ == "__main__":
    main()
