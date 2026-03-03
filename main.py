# main.py

from servicios.biblioteca_servicio import BibliotecaServicio

def menu():
    print("\n===== BIBLIOTECA DIGITAL =====")
    print("1. Añadir libro")
    print("2. Registrar usuario")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Buscar libro por título")
    print("6. Listar libros de usuario")
    print("7. Salir")

def main():
    biblioteca = BibliotecaServicio()

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            categoria = input("Categoría: ")
            isbn = input("ISBN: ")
            biblioteca.añadir_libro(titulo, autor, categoria, isbn)

        elif opcion == "2":
            nombre = input("Nombre: ")
            user_id = input("ID: ")
            biblioteca.registrar_usuario(nombre, user_id)

        elif opcion == "3":
            user_id = input("ID usuario: ")
            isbn = input("ISBN libro: ")
            biblioteca.prestar_libro(user_id, isbn)

        elif opcion == "4":
            user_id = input("ID usuario: ")
            isbn = input("ISBN libro: ")
            biblioteca.devolver_libro(user_id, isbn)

        elif opcion == "5":
            titulo = input("Título: ")
            resultados = biblioteca.buscar_por_titulo(titulo)
            for libro in resultados:
                print(libro)

        elif opcion == "6":
            user_id = input("ID usuario: ")
            libros = biblioteca.listar_libros_usuario(user_id)
            for libro in libros:
                print(libro)

        elif opcion == "7":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()