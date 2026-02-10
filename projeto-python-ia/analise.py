import csv

# Ler arquivo CSV
dados = []
with open('dados.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        dados.append(linha)

# Simulação de consulta tipo SQL
total = len(dados)

# Simulação de IA generativa (texto gerado com base nos dados)
resumo = f"""
Análise dos Dados
-----------------
Total de registros: {total}

Este é um exemplo de projeto integrando:
- Python para manipulação
- Conceito de consulta estilo SQL
- Geração de texto inspirada em IA generativa
"""

print(resumo)

