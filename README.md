# Conferência de Estoque (Terminal)

Um programa em Python desenvolvido para simular a rotina de conferência física e identificação de divergências em armazéns e centros de distribuição (WMS - Warehouse Management System).

---

## 📌 Sobre o Projeto

Durante o processo de inventário ou recebimento em um armazém, o conferente checa se as mercadorias físicas correspondem aos registros do sistema. 

Este sistema lê a base esperada de produtos, coleta os dados bipados/digitados pelo operador no terminal, compara as informações em tempo real e exporta um relatório com as divergências encontradas.

### Tipos de Divergências Identificadas:
1. **Código não cadastrado:** Produto físico encontrado no armazém que não consta no sistema.
2. **Localização diferente:** Produto armazenado em rua, prateleira ou nível divergente do cadastro.
3. **Quantidade diferente:** Diferença entre o saldo registrado no sistema e a contagem física (falta ou sobra).

---

## 🛠️ Tecnologias e Decisões Técnicas

- **Linguagem:** Python 3 (sem bibliotecas externas, utilizando apenas o módulo nativo `csv`).
- **Estruturas de Dados:** Uso de **Dicionários** (`dict`) para carregar o estoque esperado, permitindo buscas instantâneas por código em tempo constante ($O(1)$).
- **Tratamento de Exceções:** Uso de blocos `try/except` para garantir que o programa não quebre caso o arquivo não seja encontrado (`FileNotFoundError`) ou o usuário digite texto no campo de quantidade (`ValueError`).
- **Gerenciamento de Arquivos:** Uso da declaração `with open(...)` para garantir que os arquivos sejam fechados com segurança pelo sistema operacional.

---

## 📁 Estrutura de Arquivos

```text
conferencia-estoque/
├── estoque.csv           # Base esperada do armazém (12 produtos)
├── main.py               # Código-fonte da aplicação
├── divergencias.csv      # Arquivo gerado com o relatório de inconsistências
├── .gitignore            # Arquivos ignorados pelo controle de versão
└── README.md             # Documentação do projeto
```

---

## 🚀 Como Executar o Projeto

### Pré-requisitos:
- Python 3 instalado na máquina.

### Passo a passo:
1. Clone o repositório ou navegue até a pasta do projeto:
   ```bash
   cd conferencia-estoque
   ```

2. Execute o programa principal:
   ```bash
   py main.py
   ```
   *(ou `python main.py` / `python3 main.py` dependendo do seu sistema operacional)*.

3. Siga as instruções no terminal informando código, localização e quantidade contada.
4. Digite `fim` no campo de código para encerrar a contagem e gerar o relatório.

---

## 📋 Exemplo de Execução

### Entrada no terminal:
```text
Código do produto: P001
Localização encontrada: A-01-01
Quantidade contada: 50
-> Item P001 registrado com sucesso!

Código do produto: P002
Localização encontrada: A-01-02
Quantidade contada: 28
-> Item P002 registrado com sucesso!

Código do produto: P999
Localização encontrada: Z-01-01
Quantidade contada: 10
-> Item P999 registrado com sucesso!

Código do produto: fim
```

### Saída no terminal:
```text
==================================================
        RELATÓRIO DE CONFERÊNCIA DE ESTOQUE        
==================================================

Foram encontradas 2 divergência(s):

[1] Código: P002
    Tipo:       Quantidade diferente
    Esperado:   30
    Encontrado: 28
--------------------------------------------------
[2] Código: P999
    Tipo:       Código não cadastrado
    Esperado:   Não consta no sistema
    Encontrado: Loc: Z-01-01 | Qtd: 10
--------------------------------------------------

-> Arquivo 'divergencias.csv' gerado com sucesso!
```

---

## 🤖 Como usei IA neste projeto

Utilizei a IA como um assistente de documentação técnica para acelerar pesquisas sobre a biblioteca nativa `csv` e comandos do Git, além de utilizá-la para revisão de código e simulação de testes de mesa. Todo o código, regras de negócio e execução foram implementados e testados por mim no VS Code.


---

## 👤 Autor

Desenvolvido por **Pedro Melo**  
Estudante de Análise e Desenvolvimento de Sistemas (ADS).