# modelos/libro.py
class Libro:
    """
    Modelo que representa un libro dentro del sistema.
    Solo contiene datos (no lógica de negocio).
    """
    def __init__(self, titulo, autor, categoria, isbn):
        # Título y autor se almacenan como tupla (inmutable)
        self._titulo_autor = (titulo, autor)
        self._categoria = categoria
        self._isbn = isbn

    # Encapsulamiento mediante propiedades
    @property
    def titulo(self):
        return self._titulo_autor[0]

    @property
    def autor(self):
        return self._titulo_autor[1]

    @property
    def categoria(self):
        return self._categoria

    @property
    def isbn(self):
        return self._isbn

    def __str__(self):
        return f"{self.titulo} - {self.autor} | Categoría: {self.categoria} | ISBN: {self.isbn}"