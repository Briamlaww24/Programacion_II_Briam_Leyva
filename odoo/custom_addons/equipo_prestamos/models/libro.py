from odoo import fields, models

class Libro(models.Model):
    _name = 'equipo.prestamos.libro'
    _description = 'Libro disponible para préstamo'

    name = fields.Char(string='Título', required=True, default='Nuevo Libro')
    autor = fields.Char(string='Autor')
    isbn = fields.Char(string='ISBN')
    
    categoria = fields.Selection([
        ('ficcion', 'Ficción'),
        ('no_ficcion', 'No Ficción'),
        ('ciencia', 'Ciencia'),
        ('historia', 'Historia'),
        ('otro', 'Otro'),
    ], string='Categoría')
    
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('prestado', 'Prestado'),
        ('mantenimiento', 'En mantenimiento'),
    ], string='Estado', default='disponible')