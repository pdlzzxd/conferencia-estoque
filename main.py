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

def comparar_estoque(estoque_esperado, itens_contados):
    """Compara a contagem física com o estoque esperado e identifica divergências."""
    divergencias = []
    
    for item in itens_contados:
        codigo = item['codigo']
        loc_contada = item['localizacao']
        qtd_contada = item['quantidade']
        
        # Divergência 1: Código não cadastrado no sistema
        if codigo not in estoque_esperado:
            divergencias.append({
                'codigo': codigo,
                'tipo': 'Código não cadastrado',
                'esperado': 'Não consta no sistema',
                'encontrado': f"Loc: {loc_contada} | Qtd: {qtd_contada}"
            })
            continue  # Passa para o próximo item, pois não temos como comparar o resto
            
        # Dados que o sistema esperava encontrar
        esperado = estoque_esperado[codigo]
        
        # Divergência 2: Localização física diferente da esperada
        if loc_contada != esperado['localizacao']:
            divergencias.append({
                'codigo': codigo,
                'tipo': 'Localização diferente',
                'esperado': esperado['localizacao'],
                'encontrado': loc_contada
            })
            
        # Divergência 3: Quantidade contada diferente da esperada
        if qtd_contada != esperado['quantidade']:
            divergencias.append({
                'codigo': codigo,
                'tipo': 'Quantidade diferente',
                'esperado': str(esperado['quantidade']),
                'encontrado': str(qtd_contada)
            })
            
    return divergencias

# Teste automático da comparação
if __name__ == '__main__':
    # Carregamos o estoque real
    estoque = carregar_estoque('estoque.csv')
    
    # Criamos 3 itens fictícios para testar os 3 tipos de divergência:
    # 1. P001 com quantidade errada (esperado: 50, contamos: 45)
    # 2. P002 com localização errada (esperado: A-01-02, contamos: B-99-99)
    # 3. P999 que nem existe no estoque
    teste_itens = [
        {'codigo': 'P001', 'localizacao': 'A-01-01', 'quantidade': 45},
        {'codigo': 'P002', 'localizacao': 'B-99-99', 'quantidade': 30},
        {'codigo': 'P999', 'localizacao': 'X-00-00', 'quantidade': 10}
    ]
    
    resultado = comparar_estoque(estoque, teste_itens)
    print("\nDivergências encontradas no teste:")
    for d in resultado:
        print(d)