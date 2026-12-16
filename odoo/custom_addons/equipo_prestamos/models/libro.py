from odoo import fields, models

class Libro(models.Model):
    _name = 'equipo.prestamos.libro'
    _description = 'Libro disponible para préstamo'

    name = fields.Char(string='Título', required=True, default='Nuevo Libro')
    isbn = fields.Char(string='ISBN')
    paginas = fields.Integer(string='Número de páginas', default=0)

    autor_principal_id = fields.Many2one(
        'equipo.prestamos.autor',
        string='Autor principal',
        ondelete='set null',
    )
    coautores_ids = fields.Many2many(
        'equipo.prestamos.autor',
        relation='equipo_prestamos_libro_autor_rel',
        column1='libro_id',
        column2='autor_id',
        string='Coautores',
    )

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
