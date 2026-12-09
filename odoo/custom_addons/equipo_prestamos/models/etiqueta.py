from odoo import fields, models

class Etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'Etiqueta de equipos'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código Etiqueta')
    descripcion = fields.Char(string='Descripción')
