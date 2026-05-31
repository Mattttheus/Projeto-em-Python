from graphviz import Digraph
import os

def criar_arvore(caminho, grafo=None, pai=None):
    if grafo is None:
        grafo = Digraph(comment="Árvore de Diretórios")
    for item in os.listdir(caminho):
        caminho_completo = os.path.join(caminho, item)
        grafo.node(caminho_completo, item)
        if pai:
            grafo.edge(pai, caminho_completo)
        if os.path.isdir(caminho_completo):
            criar_arvore(caminho_completo, grafo, caminho_completo)
    return grafo

# Exemplo de uso
grafo = criar_arvore("C:/Users/Matheus/Documents")
grafo.render("arvore_diretorios", format="png", view=True)
