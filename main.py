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
            continue
            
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

def exibir_resumo(divergencias):
    """Exibe no terminal o resumo das divergências encontradas."""
    print("\n" + "=" * 50)
    print("        RELATÓRIO DE CONFERÊNCIA DE ESTOQUE        ")
    print("=" * 50)
    
    if not divergencias:
        print("\nParabéns! Nenhuma divergência encontrada.")
        print("O estoque físico está 100% alinhado com o sistema.\n")
        return

    print(f"\nForam encontradas {len(divergencias)} divergência(s):\n")
    for i, d in enumerate(divergencias, start=1):
        print(f"[{i}] Código: {d['codigo']}")
        print(f"    Tipo:       {d['tipo']}")
        print(f"    Esperado:   {d['esperado']}")
        print(f"    Encontrado: {d['encontrado']}")
        print("-" * 50)

def exportar_divergencias(caminho_arquivo, divergencias):
    """Grava as divergências em um novo arquivo CSV."""
    if not divergencias:
        return

    colunas = ['codigo', 'tipo', 'esperado', 'encontrado']
    
    try:
        with open(caminho_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
            escritor = csv.DictWriter(arquivo, fieldnames=colunas)
            escritor.writeheader()
            escritor.writerows(divergencias)
        print(f"\n-> Arquivo '{caminho_arquivo}' gerado com sucesso!")
    except Exception as erro:
        print(f"Erro ao exportar o arquivo: {erro}")

def main():
    """Função principal que orquestra a execução do programa."""
    arquivo_estoque = 'estoque.csv'
    arquivo_divergencias = 'divergencias.csv'
    
    print("=" * 50)
    print("     SISTEMA DE CONFERÊNCIA DE ESTOQUE (WMS)     ")
    print("=" * 50)
    
    # 1. Carrega dados do sistema
    estoque_esperado = carregar_estoque(arquivo_estoque)
    if estoque_esperado is None:
        print("Execução interrompida: base de dados não encontrada.")
        return
        
    print(f"-> Base de dados carregada com {len(estoque_esperado)} produtos cadastrados.")
    
    # 2. Coleta contagem do usuário
    itens_contados = coletar_contagem()
    if not itens_contados:
        print("\nNenhum produto foi conferido. Programa finalizado.")
        return
        
    # 3. Compara estoque com a contagem física
    divergencias = comparar_estoque(estoque_esperado, itens_contados)
    
    # 4. Mostra o relatório no terminal
    exibir_resumo(divergencias)
    
    # 5. Exporta divergências para arquivo CSV
    exportar_divergencias(arquivo_divergencias, divergencias)
    
    print("\nProcesso de conferência concluído com sucesso!")

# Ponto de entrada do programa
if __name__ == '__main__':
    main()