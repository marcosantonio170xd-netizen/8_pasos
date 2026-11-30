from motor.ratios import calcular_per

empresas= [
("META", 520, 20),
("NU", 14, 0.4),
("EMPRESA_X", 50, 0)
]

for ticker, precio, beneficio in empresas:
    try:
        per = calcular_per(precio, beneficio)
        print(f"{ticker} -> PER: {per:.2f}")
    except ValueError as e:
        print(f"{ticker} -> Error: {e}")