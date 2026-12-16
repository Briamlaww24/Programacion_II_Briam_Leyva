# -*- coding: utf-8 -*-

Autor = env['equipo.prestamos.autor']
Libro = env['equipo.prestamos.libro']

AUTORES = [
    {'name': 'Briam Leyva', 'nacionalidad': 'Cubana'},
    {'name': 'Albert Enstein', 'nacionalidad': 'Americana'},
    {'name': 'Frederick Kavop', 'nacionalidad': 'Noruega'},
    {'name': 'George Lucas', 'nacionalidad': 'Americana'},
    {'name': 'Conde Alfredo', 'nacionalidad': 'Italiana'},
    {'name': 'El profe Alex', 'nacionalidad': 'Cubana'},
    {'name': 'Tony Stark', 'nacionalidad': 'Americana'},
]

LIBROS = [
    {'name': 'El libro de la vida', 'isbn': 'BK-001', 'paginas': 180, 'autor': 'Briam Leyva',
     'categoria': 'historia', 'estado': 'disponible'},
    {'name': 'Fundamentos Físicos', 'isbn': 'BK-002', 'paginas': 260, 'autor': 'Albert Enstein',
     'categoria': 'ciencia', 'estado': 'disponible'},
    {'name': 'Una historia random', 'isbn': 'BK-003', 'paginas': 320, 'autor': 'Frederick Kavop',
     'categoria': 'otro', 'estado': 'prestado'},
    {'name': 'Star Wars', 'isbn': 'BK-004', 'paginas': 420, 'autor': 'George Lucas',
     'categoria': 'ficcion', 'estado': 'prestado'},
    {'name': 'La primera Gran Guerra', 'isbn': 'BK-005', 'paginas': 340, 'autor': 'Conde Alfredo',
     'categoria': 'historia', 'estado': 'disponible'},
    {'name': 'Matemática I', 'isbn': 'BK-006', 'paginas': 280, 'autor': 'El profe Alex',
     'categoria': 'ciencia', 'estado': 'mantenimiento'},
    {'name': 'IronMan I', 'isbn': 'BK-007', 'paginas': 190, 'autor': 'Tony Stark',
     'categoria': 'ficcion', 'estado': 'disponible'},
]

# Actividad 1: crear al menos cinco autores con create().
autores_creados = 0
for datos_autor in AUTORES:
    autor = Autor.search([('name', '=', datos_autor['name'])], limit=1)
    if not autor:
        autor = Autor.create(datos_autor)
        autores_creados += 1
    else:
        autor.write({'nacionalidad': datos_autor['nacionalidad']})
    print('Autor disponible:', autor.id, autor.name)

print('Actividad 1: autores creados en esta ejecución:', autores_creados)
print('Total de autores:', Autor.search_count([]))

# Actividad 2: crear libros y asignar autor_principal_id correctamente.
libros_creados = 0
for datos_libro in LIBROS:
    libro = Libro.search([('isbn', '=', datos_libro['isbn'])], limit=1)
    autor = Autor.search([('name', '=', datos_libro['autor'])], limit=1)
    valores = {
        'name': datos_libro['name'],
        'isbn': datos_libro['isbn'],
        'paginas': datos_libro['paginas'],
        'autor_principal_id': autor.id,
        'categoria': datos_libro['categoria'],
        'estado': datos_libro['estado'],
    }
    if not libro:
        libro = Libro.create(valores)
        libros_creados += 1
    else:
        libro.write(valores)
    print('Libro disponible:', libro.id, libro.isbn, 'Autor:', libro.autor_principal_id.name)

print('Actividad 2: libros creados en esta ejecución:', libros_creados)
print('Total de libros:', Libro.search_count([]))

# Actividad 3: consultar todos los registros del primer modelo usando search().
autores = Autor.search([], order='name asc')
print('\nActividad 3: todos los autores consultados con search([])')
for autor in autores:
    print(autor.id, autor.name, autor.nacionalidad)

env.cr.commit()
print('\nDatos de demostración confirmados en la base de datos.')
