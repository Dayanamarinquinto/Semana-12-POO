# servicios/biblioteca_servicio.py

from modelos.libro import Libro
from modelos.usuario import Usuario

class BibliotecaServicio:
    """
    Contiene la lógica del negocio.
    Administra libros, usuarios y préstamos.
    """

    def __init__(self):
        # Diccionario: ISBN -> Libro
        self._libros_disponibles = {}

        # Diccionario: ID -> Usuario
        self._usuarios = {}

        # Conjunto para garantizar IDs únicos
        self._ids_usuarios = set()

    # ---------------- LIBROS ----------------

    def añadir_libro(self, titulo, autor, categoria, isbn):
        if isbn in self._libros_disponibles:
            print("El libro ya existe.")
            return
        libro = Libro(titulo, autor, categoria, isbn)
        self._libros_disponibles[isbn] = libro
        print("Libro añadido correctamente.")

    def quitar_libro(self, isbn):
        if isbn in self._libros_disponibles:
            del self._libros_disponibles[isbn]
            print("Libro eliminado.")
        else:
            print("Libro no encontrado.")

    # ---------------- USUARIOS ----------------

    def registrar_usuario(self, nombre, user_id):
        if user_id in self._ids_usuarios:
            print("El ID ya está registrado.")
            return
        usuario = Usuario(nombre, user_id)
        self._usuarios[user_id] = usuario
        self._ids_usuarios.add(user_id)
        print("Usuario registrado correctamente.")

    def dar_baja_usuario(self, user_id):
        if user_id in self._usuarios:
            del self._usuarios[user_id]
            self._ids_usuarios.remove(user_id)
            print("Usuario eliminado.")
        else:
            print("Usuario no encontrado.")

    # ---------------- PRÉSTAMOS ----------------

    def prestar_libro(self, user_id, isbn):
        if user_id not in self._usuarios:
            print("Usuario no existe.")
            return

        if isbn not in self._libros_disponibles:
            print("Libro no disponible.")
            return

        usuario = self._usuarios[user_id]
        libro = self._libros_disponibles.pop(isbn)

        usuario.prestar_libro(libro)
        print("Libro prestado correctamente.")

    def devolver_libro(self, user_id, isbn):
        if user_id not in self._usuarios:
            print("Usuario no existe.")
            return

        usuario = self._usuarios[user_id]
        libro = usuario.devolver_libro(isbn)

        if libro:
            self._libros_disponibles[isbn] = libro
            print("Libro devuelto correctamente.")
        else:
            print("El usuario no tiene ese libro.")

    # ---------------- BÚSQUEDAS ----------------

    def buscar_por_titulo(self, titulo):
        return [libro for libro in self._libros_disponibles.values()
                if libro.titulo.lower() == titulo.lower()]

    def buscar_por_autor(self, autor):
        return [libro for libro in self._libros_disponibles.values()
                if libro.autor.lower() == autor.lower()]

    def buscar_por_categoria(self, categoria):
        return [libro for libro in self._libros_disponibles.values()
                if libro.categoria.lower() == categoria.lower()]

    def listar_libros_usuario(self, user_id):
        if user_id in self._usuarios:
            return self._usuarios[user_id].libros_prestados
        return []