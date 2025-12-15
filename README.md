# 📊 Carteira Digital – Análise de Rentabilidade com Python

Este projeto é um script em **Python** que permite cadastrar rentabilidades de uma carteira de investimentos e gerar um **relatório estatístico completo**, utilizando a biblioteca **NumPy**.

O objetivo é facilitar a análise básica de desempenho de uma carteira financeira de forma simples e interativa via terminal.

---

## 🚀 Funcionalidades

- Entrada interativa de rentabilidades (ex: `0.05` para 5%)
- Validação de dados (evita entradas vazias ou inválidas)
- Cálculo automático de:
  - Média
  - Mediana
  - Desvio padrão
  - Maior rentabilidade
  - Menor rentabilidade
- Exibição de relatório formatado no terminal

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **NumPy**

---

## 📦 Instalação

1. Clone este repositório:
```bash
git clone https://github.com/seu-usuario/carteira-digital-python.git
```
2. Acesse o diretório do projeto:
```bash
cd carteira-digital-python
```
3. Instale a dependência necessária:
```bash
pip install numpy
```

4. Script Python Google Colab
```bash
import numpy as np

def get_portfolio_returns():
  print('==== BEM VINDO A CARTEIRA DIGITAL ====')
  rentabilidade_carteira = np.array([])

  while True:
    try:
      rentabilidade_input = input('Digite a rentabilidade da carteira (ex: 0.05 para 5%): ')

      if not rentabilidade_input.strip():
          print("Entrada vazia detectada. Por favor, digite um valor numérico.")
          continue

      rentabilidade = float(rentabilidade_input)
      rentabilidade_carteira = np.append(rentabilidade_carteira, rentabilidade)

    except ValueError:
      print("Entrada inválida. Por favor, digite um número para a rentabilidade.")
      continue

    continuar_add = input("Deseja cadastrar mais rentabilidades? [S/N] ").lower().strip()

    if continuar_add == 'n':
      break
    elif continuar_add != 's':
      print("Entrada inválida. Por favor, digite 'S' para sim ou 'N' para não.")

  return rentabilidade_carteira

def display_portfolio_metrics(rentabilidade_carteira):
  if rentabilidade_carteira.size == 0:
    print("Nenhuma rentabilidade foi inserida para análise.")
    return

  
  media = np.mean(rentabilidade_carteira)
  mediana = np.median(rentabilidade_carteira)
  desvio_padrao = np.std(rentabilidade_carteira)
  rentabilidade_maxima = np.max(rentabilidade_carteira)
  rentabilidade_minima = np.min(rentabilidade_carteira)

 
  print(f'\n--- Relatório da Carteira ---')
  print(f'Carteira Atual: {rentabilidade_carteira}')
  print(f'Média da Carteira: {media:.2%}')
  print(f'Mediana da Carteira: {mediana:.2%}')
  print(f'Desvio Padrão da Carteira: {desvio_padrao:.2%}')
  print(f'Maior rentabilidade da Carteira: {rentabilidade_maxima:.2%}')
  print(f'Menor rentabilidade da Carteira: {rentabilidade_minima:.2%}')
  print(f'----------------------------')


portfolio_returns = get_portfolio_returns()
display_portfolio_metrics(portfolio_returns)
```

Exemplo de entrada:
```bash
Digite a rentabilidade da carteira (ex: 0.05 para 5%): 0.08
Deseja cadastrar mais rentabilidades? [S/N] s
Digite a rentabilidade da carteira (ex: 0.05 para 5%): 0.04
Deseja cadastrar mais rentabilidades? [S/N] n
```

📊 Exemplo de Saída
```bash
--- Relatório da Carteira ---
Carteira Atual: [0.08 0.04]
Média da Carteira: 6.00%
Mediana da Carteira: 6.00%
Desvio Padrão da Carteira: 2.00%
Maior rentabilidade da Carteira: 8.00%
Menor rentabilidade da Carteira: 4.00%
----------------------------
```
