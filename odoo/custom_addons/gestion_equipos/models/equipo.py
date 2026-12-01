from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Equipo(models.Model):
    _name = 'gestion_equipos.equipo'
    _description = 'Equipo'
    order = 'fecha_adquisicion desc'

    name = fields.Char(string='Nombre del Equipo', required=True)
    descripcion = fields.Text(string='Descripción')
    fecha_adquisicion = fields.Date(string='Fecha de Adquisición')
    estado = fields.Selection([
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('mantenimiento', 'Mantenimiento'),
    ], string='Estado', default='activo')
    ubicacion = fields.Char(string='Ubicación')
    responsable_id = fields.Many2one('res.users', string='Responsable')

    @api.constrains('fecha_adquisicion')
    def _check_fecha_adquisicion(self):
        for record in self:
            if record.fecha_adquisicion and record.fecha_adquisicion > fields.Date.today():
                raise ValidationError("La fecha de adquisición no puede ser futura.")

    @api.constrains('cantidad', 'costo_unitario')
    def _compute_costo_serie(self):
        for record in self:
            if record.cantidad < 0 or record.costo_unitario < 0:
                raise ValidationError("La cantidad y el costo unitario no pueden ser negativos.")
            else:
                record.costo_serie = record.cantidad * record.costo_unitario