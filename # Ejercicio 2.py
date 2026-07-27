# Ejercicio 2.10 - Sobrecarga de métodos (versión Python, POO)
# Python no soporta sobrecarga nativa: la emulamos con parámetros
# opcionales (None), tanto en el constructor como en calcular_valor.

class Parte:
    """Una parte del pedido: tiene nombre y valor."""
    def __init__(self, nombre: str, valor: float):
        self.nombre = nombre
        self.valor = valor

    def __str__(self):
        return f"{self.nombre} (${self.valor:,.0f})"


class Pedido:
    """Pedido de restaurante: primer plato, segundo plato, bebida y postre."""

    # "Sobrecarga" del constructor: las tres firmas del enunciado
    # (primer, bebida) | (primer, segundo, bebida) | (primer, segundo, bebida, postre)
    def __init__(self, primer_plato: Parte, bebida: Parte,
                 segundo_plato: Parte = None, postre: Parte = None):
        self.primer_plato = primer_plato
        self.segundo_plato = segundo_plato
        self.bebida = bebida
        self.postre = postre

    def calcular_valor(self) -> float:
        """Suma el valor de las partes presentes en el pedido."""
        total = self.primer_plato.valor + self.bebida.valor
        if self.segundo_plato is not None:
            total += self.segundo_plato.valor
        if self.postre is not None:
            total += self.postre.valor
        return total

    def __str__(self):
        partes = [self.primer_plato, self.segundo_plato, self.bebida, self.postre]
        detalle = ", ".join(str(p) for p in partes if p is not None)
        return f"[{detalle}] -> Total: ${self.calcular_valor():,.0f}"


def main():
    # Partes disponibles
    sancocho = Parte("Sancocho", 8000)
    ajiaco   = Parte("Ajiaco", 9000)
    bandeja  = Parte("Bandeja paisa", 25000)
    pechuga  = Parte("Pechuga a la plancha", 18000)
    limonada = Parte("Limonada", 5000)
    jugo     = Parte("Jugo de mora", 6000)
    flan     = Parte("Flan de caramelo", 7000)

    # Tres pedidos usando las tres "firmas"
    pedido1 = Pedido(sancocho, limonada)
    pedido2 = Pedido(ajiaco, jugo, segundo_plato=pechuga)
    pedido3 = Pedido(ajiaco, jugo, segundo_plato=bandeja, postre=flan)

    for i, p in enumerate([pedido1, pedido2, pedido3], start=1):
        print(f"Pedido {i}: {p}")


if __name__ == "__main__":
    main()