#!/usr/bin/env python3
"""Calcula o contraste entre duas cores (fórmula da WCAG 2.x).
Uso: python contraste.py "#333333" "#ffffff"      Requer só Python 3."""
import sys

def rgb(c):
    c = c.strip().lstrip('#')
    if len(c) == 3:
        c = ''.join(x * 2 for x in c)
    if len(c) != 6:
        raise ValueError(c)
    return [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]

def luminancia(c):
    r, g, b = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb(c)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Uso: python contraste.py "#texto" "#fundo"')
    try:
        a, b = sorted((luminancia(x) for x in sys.argv[1:]), reverse=True)
    except ValueError:
        sys.exit('Cor inválida. Use o formato #rrggbb ou #rgb, sem transparência.')
    r = (a + 0.05) / (b + 0.05)
    ok = lambda m: 'atende' if r >= m else 'NÃO atende'
    print(f'Contraste {int(r * 100) / 100}:1')
    print(f'Texto comum (4,5): {ok(4.5)}')
    print(f'Texto grande, ícone, borda, foco (3): {ok(3)}')
