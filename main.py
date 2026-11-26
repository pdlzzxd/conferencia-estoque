import csv

def carregar_estoque(caminho_arquivo):
    """Lê o arquivo CSV do estoque e retorna um dicionário com os produtos."""
    estoque = {}
    
    try:
        with open(caminho_arquivo, mode='r', encoding='utf-8') as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                codigo = linha['codigo'].strip()
                localizacao = linha['localizacao'].strip()
                quantidade = int(linha['quantidade'].strip())
                
                estoque[codigo] = {
                    'localizacao': localizacao,
                    'quantidade': quantidade
                }
        return estoque
        
    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_arquivo}' não foi encontrado.")
        return None

# Teste da função
if __name__ == '__main__':
    dados = carregar_estoque('estoque.csv')
    print("Estoque carregado com sucesso:")
    print(dados)
