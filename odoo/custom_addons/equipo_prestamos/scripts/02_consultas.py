# -*- coding: utf-8 -*-

Autor = env['equipo.prestamos.autor']
Libro = env['equipo.prestamos.libro']

# Los libros tienen el campo Integer paginas para las actividades 17–20.
# Actividad 4: consultar un registro específico utilizando browse().
libro_id = Libro.search([('isbn', '=', 'BK-001')], limit=1).id
libro = Libro.browse(libro_id)
print('\nACTIVIDAD 4 — browse()')
print(libro.id, libro.name, libro.isbn, libro.autor_principal_id.name)

# Actividad 5: aplicar un dominio con condiciones mediante search().
libros = Libro.search([('categoria', '=', 'ciencia'), ('estado', '=', 'disponible')])
print('\nACTIVIDAD 5 — search() con dominio')
for libro in libros:
    print(libro.name, libro.categoria, libro.estado)

# Actividad 6: modificar dos o más campos utilizando write().
libro = Libro.search([('isbn', '=', 'BK-007')], limit=1)
print('\nACTIVIDAD 6 — valores antes de write()')
print(libro.name, libro.categoria, libro.estado)
libro.write({'name': 'IronMan I actualizado', 'categoria': 'no_ficcion', 'estado': 'prestado'})
print('Valores después de write():', libro.name, libro.categoria, libro.estado)

# Actividad 7: buscar y modificar varios registros que cumplan una condición.
libros = Libro.search([('isbn', 'in', ['BK-001', 'BK-005'])])
print('\nACTIVIDAD 7 — registros encontrados con search()')
for libro in libros:
    print(libro.isbn, libro.name, libro.estado)
libros.write({'estado': 'prestado'})
print('Estados después de write():', libros.mapped('estado'))

# Actividad 8: demostrar que existe un registro y eliminarlo con unlink().
autor = Autor.search([], order='id asc', limit=1)
libro = Libro.create({
    'name': 'Libro temporal para eliminar',
    'isbn': 'DEL-DEMO-001',
    'autor_principal_id': autor.id,
    'categoria': 'otro',
    'estado': 'disponible',
    'paginas': 1,
})
print('\nACTIVIDAD 8 — existe antes de unlink():', bool(libro))
libro.unlink()
print('Existe después de unlink():', bool(Libro.search([('isbn', '=', 'DEL-DEMO-001')])))

# Actividad 9: buscar libros relacionados con un autor específico.
autor = Autor.search([('name', '=', 'Briam Leyva')], limit=1)
libros = Libro.search([('autor_principal_id', '=', autor.id)])
print('\nACTIVIDAD 9 — libros del autor:', autor.name)
for libro in libros:
    print(libro.name, libro.isbn)

# Actividad 10: acceder desde el autor a sus libros One2many.
print('\nACTIVIDAD 10 — libros relacionados desde el autor')
for libro in autor.libros_principales_ids:
    print(libro.name, libro.isbn)

# Actividad 11: combinar operadores lógicos &, | y ! en un dominio.
dominio = [
    '|',
    '&', ('categoria', '=', 'ciencia'), ('estado', '=', 'disponible'),
    '!', ('estado', '=', 'mantenimiento'),
]
libros = Libro.search(dominio)
print('\nACTIVIDAD 11 — dominio &, | y !')
print('Dominio:', dominio)
for libro in libros:
    print(libro.name, libro.categoria, libro.estado)

# Actividad 12: ordenar con order y limitar con limit.
libros = Libro.search([], order='name desc', limit=3)
print('\nACTIVIDAD 12 — order y limit')
for libro in libros:
    print(libro.name, libro.isbn)

# Actividad 13: paginación mediante limit y offset.
libros = Libro.search([], order='id asc', limit=3, offset=2)
print('\nACTIVIDAD 13 — limit y offset')
for libro in libros:
    print(libro.id, libro.name, libro.isbn)

# Actividad 14: acceder a información por campos relacionados.
libros = Libro.search([('isbn', '=like', 'BK-%')], order='id asc')
print('\nACTIVIDAD 14 — autor principal y coautores')
for libro in libros:
    print('Libro:', libro.name)
    print('Autor principal:', libro.autor_principal_id.name)
    print('Coautores:', libro.coautores_ids.mapped('name'))

# Actividad 15: contar registros con search_count().
cantidad = Libro.search_count([('isbn', '=like', 'BK-%')])
print('\nACTIVIDAD 15 — search_count():', cantidad)

# Actividad 16: agrupar por categoría usando _read_group() y id:count.
grupos = Libro._read_group([('isbn', '=like', 'BK-%')], ['categoria'], ['id:count'])
print('\nACTIVIDAD 16 — _read_group() por categoría')
print(grupos)

# Actividad 17: calcular la suma de páginas.
resultado = Libro._read_group([('isbn', '=like', 'BK-%')], [], ['paginas:sum'])
print('\nACTIVIDAD 17 — sum(paginas):', resultado)

# Actividad 18: calcular el promedio de páginas.
resultado = Libro._read_group([('isbn', '=like', 'BK-%')], [], ['paginas:avg'])
print('\nACTIVIDAD 18 — avg(paginas):', resultado)

# Actividad 19: obtener el mínimo y máximo de páginas.
resultado = Libro._read_group(
    [('isbn', '=like', 'BK-%')], [], ['paginas:min', 'paginas:max']
)
print('\nACTIVIDAD 19 — min(paginas) y max(paginas):', resultado)

# Actividad 20: combinar agrupación, conteo, suma y promedio; interpretar resultados.
grupos = Libro._read_group(
    [('isbn', '=like', 'BK-%')],
    ['categoria'],
    ['id:count', 'paginas:sum', 'paginas:avg'],
)
print('\nACTIVIDAD 20 — agrupación y agregaciones por categoría')
print(grupos)
for categoria, cantidad, total_paginas, promedio_paginas in grupos:
    print(
        'Interpretación:', categoria,
        '| libros:', cantidad,
        '| páginas acumuladas:', total_paginas,
        '| promedio de páginas:', promedio_paginas or 0,
    )

env.cr.commit()
