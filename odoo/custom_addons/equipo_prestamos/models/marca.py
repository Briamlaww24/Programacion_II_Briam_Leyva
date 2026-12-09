from odoo import fields, models

class Marca(models.Model):
    _name='equipo.prestamos.marcas'
    _description = 'Marcas de los Equipos'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Codigo de la Marca')
    descripcion = fields.Char(string='Descripción de la Marca')
