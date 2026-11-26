"""
Calcul decimal de pi avec la formule de Machin.
Auteur : Hadi Beddy

Principe :
pi/4 = 4 arctan(1/5) - arctan(1/239)
On utilise la serie alternee : arctan(x) = sum_{k>=0} (-1)^k x^(2k+1)/(2k+1).
Le calcul est fait avec Decimal pour controler la precision.
"""

from decimal import Decimal, getcontext


def arctan_inverse(q: int, precision: int) -> Decimal:
    """Calcule arctan(1/q) avec une precision suffisante.

    La boucle s'arrete quand le prochain terme est plus petit que 10^(-precision-5).
    Comme la serie est alternee et ses termes decroissent vers 0, l'erreur est majoree
    par le premier terme oublie.
    """
    if q <= 1:
        raise ValueError("q doit etre un entier strictement superieur a 1")

    x = Decimal(1) / Decimal(q)
    x2 = x * x
    terme = x
    somme = Decimal(0)
    k = 0
    seuil = Decimal(10) ** (-(precision + 5))

    while abs(terme) > seuil:
        somme += terme / Decimal(2 * k + 1)
        k += 1
        terme *= -x2

    return +somme


def pi_machin(nb_decimales: int) -> Decimal:
    """Renvoie une approximation de pi avec nb_decimales chiffres apres la virgule."""
    if nb_decimales < 1:
        raise ValueError("nb_decimales doit etre positif")

    getcontext().prec = nb_decimales + 10
    pi = 16 * arctan_inverse(5, nb_decimales) - 4 * arctan_inverse(239, nb_decimales)
    return +pi


def format_decimal(x: Decimal, nb_decimales: int) -> str:
    """Formate un Decimal avec exactement nb_decimales chiffres apres la virgule."""
    return f"{x:.{nb_decimales}f}"


if __name__ == "__main__":
    n = int(input("Nombre de decimales de pi souhaitees : "))
    approximation = pi_machin(n)
    print(format_decimal(approximation, n))
