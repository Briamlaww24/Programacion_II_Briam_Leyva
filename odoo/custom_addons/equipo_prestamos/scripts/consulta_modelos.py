#Instancia de modelo 
Equipo=env['equipo.prestamos.equipo']

#recuperar datos
etiquetas=Etiqueta.search([])

#imprimir ids
etiqueta_ids

#tamaño de un arreglo
len(arreglo)

#filtrar datos de una base de datos
equipos.filtered(lambda e: e.estado == 'disponible')

#para borrar cache(luego hay que volver a 
#montar los modelos y consultar en la base de datos)
env.cr.rollback()
env.invalidate_all()


# recorrer con condicionales
for equipo in esquipos:
    print("Nombre del equipo: "+ equipo_name)
    if (equipo.marca_id):
        print("marca :"+ rquipo.marca_id.name)


#ver el nombre de quien esta conectado

env.user.name