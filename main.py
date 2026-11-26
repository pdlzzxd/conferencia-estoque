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

def coletar_contagem():
    """Coleta do usuário os itens contados no armazém até ele digitar 'fim'."""
    itens_contados = []
    print("\n--- INÍCIO DA CONFERÊNCIA FÍSICA ---")
    print("Digite 'fim' no código a qualquer momento para encerrar.\n")
    
    while True:
        codigo = input("Código do produto: ").strip().upper()
        
        # Se digitou fim, encerra a coleta
        if codigo == 'FIM':
            break
            
        # Validação 1: código não pode ser vazio
        if not codigo:
            print("Aviso: O código não pode ficar em branco. Tente novamente.")
            continue
            
        localizacao = input("Localização encontrada: ").strip().upper()
        if not localizacao:
            print("Aviso: A localização não pode ficar em branco. Tente novamente.")
            continue
            
        # Validação 2: quantidade deve ser um número inteiro válido
        while True:
            quantidade_texto = input("Quantidade contada: ").strip()
            try:
                quantidade = int(quantidade_texto)
                if quantidade < 0:
                    print("Aviso: A quantidade não pode ser negativa.")
                    continue
                break
            except ValueError:
                print("Aviso: Digite apenas números inteiros para a quantidade.")
                
        # Guarda o item conferido na nossa lista
        itens_contados.append({
            'codigo': codigo,
            'localizacao': localizacao,
            'quantidade': quantidade
        })
        print(f"-> Item {codigo} registrado com sucesso!")
        
    return itens_contados

# Teste da nova função
if __name__ == '__main__':
    contagem = coletar_contagem()
    print("\nResumo da contagem coletada:")
    print(contagem)