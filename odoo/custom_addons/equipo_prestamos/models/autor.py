from odoo import fields, models


class Autor(models.Model):
    _name = 'equipo.prestamos.autor'
    _description = 'Autor de libros'

    name = fields.Char(string='Nombre', required=True)
    nacionalidad = fields.Char(string='Nacionalidad')
    libros_principales_ids = fields.One2many(
        'equipo.prestamos.libro',
        'autor_principal_id',
        string='Libros como autor principal',
    )
    libros_coautor_ids = fields.Many2many(
        'equipo.prestamos.libro',
        relation='equipo_prestamos_libro_autor_rel',
        column1='autor_id',
        column2='libro_id',
        string='Libros como coautor',
    )
