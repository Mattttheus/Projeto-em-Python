import os

def listar_diretorios(caminho, nivel=0):
    # Lista todos os itens no diretório
    for item in os.listdir(caminho):
        caminho_completo = os.path.join(caminho, item)
        # Adiciona indentação para mostrar hierarquia
        print("   " * nivel + "|-- " + item)
        # Se for diretório, chama a função recursivamente
        if os.path.isdir(caminho_completo):
            listar_diretorios(caminho_completo, nivel + 1)

# Exemplo de uso
listar_diretorios("C:/Users/Matheus/Documents")
