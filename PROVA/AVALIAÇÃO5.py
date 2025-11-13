
vendas = [ 

    [1200, 1500, 1000],  # Vendedor A 

    [2100, 1900, 2500],  # Vendedor B 

    [900, 1400, 1100]    # Vendedor C 

] 

vendedorB = 1
soma = 0 
for lin in vendas[vendedorB]:
    soma+=lin

soma_total = 0
for linha in vendas:
    for valor in linha:
        soma_total += valor
print(f"A venda total do vendedorB foi de {soma} e a venda total de todos os vendedores foram {soma_total}.")