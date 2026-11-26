"""
Extraction de chiffres hexadecimaux de pi avec la formule BBP.
Auteur : Hadi Beddy

La formule BBP permet de calculer directement des chiffres hexadecimaux de pi
sans calculer tous les chiffres precedents.
"""

from math import floor


def _serie(j: int, n: int) -> float:
    """Calcule la partie utile de sum 16^(n-k)/(8k+j) modulo 1.

    Les k <= n sont traites avec pow(16, n-k, 8*k+j) pour eviter les enormes entiers.
    Les k > n forment une queue rapidement decroissante, calculee en flottants.
    """
    total = 0.0

    for k in range(n + 1):
        denominateur = 8 * k + j
        total = (total + pow(16, n - k, denominateur) / denominateur) % 1.0

    k = n + 1
    terme = 1.0
    while terme > 1e-17:
        terme = (16.0 ** (n - k)) / (8 * k + j)
        total = (total + terme) % 1.0
        k += 1

    return total


def hex_digit_pi(position: int) -> str:
    """Renvoie le chiffre hexadecimal de pi a la position donnee apres la virgule.

    position = 1 donne le premier chiffre hexadecimal apres la virgule.
    """
    if position < 1:
        raise ValueError("position doit etre >= 1")

    n = position - 1
    x = (
        4 * _serie(1, n)
        - 2 * _serie(4, n)
        - _serie(5, n)
        - _serie(6, n)
    ) % 1.0
    chiffre = floor(16 * x)
    return "0123456789ABCDEF"[chiffre]


def hex_digits_pi(debut: int, longueur: int) -> str:
    """Renvoie une suite de chiffres hexadecimaux de pi.

    debut est la position du premier chiffre apres la virgule.
    """
    if longueur < 1:
        raise ValueError("longueur doit etre >= 1")
    return "".join(hex_digit_pi(debut + i) for i in range(longueur))


if __name__ == "__main__":
    debut = int(input("Position du premier chiffre hexadecimal apres la virgule : "))
    longueur = int(input("Nombre de chiffres a afficher : "))
    print(hex_digits_pi(debut, longueur))
