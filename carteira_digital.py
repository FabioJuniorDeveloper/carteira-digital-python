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


