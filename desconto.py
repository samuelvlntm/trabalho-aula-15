"""Cálculo do total de uma compra com desconto progressivo (Black Friday)."""

# (valor mínimo, percentual de desconto), da maior faixa para a menor
FAIXAS_DE_DESCONTO = (
    (500, 0.20),
    (100, 0.10),
)


def calcular_total(valor):
    """Devolve o valor a pagar depois do desconto."""
    if valor < 0:
        raise ValueError("valor não pode ser negativo")
    for minimo, desconto in FAIXAS_DE_DESCONTO:
        if valor >= minimo:
            return valor * (1 - desconto)
    return valor