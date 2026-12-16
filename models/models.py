from odoo import fields, models
class Reparacion(models.Model):
    _name = 'parguela.reparacion'
    _description = 'Reparación de un equipo'
    name = fields.Char(string='Referencia', required=True)
    cliente = fields.Char(string='Cliente', required=True)
    equipo = fields.Char(string='Equipo')
    numero_serie = fields.Char(string='Número de serie')
    fecha_entrada = fields.Date(string='Fecha de entrada',
    default=fields.Date.context_today)
    averia = fields.Text(string='Avería')
    estado = fields.Selection(
    [
    ('recibida', 'Recibida'),
    ('reparando', 'En reparación'),
    ('lista', 'Lista para entregar'),
    ('entregada', 'Entregada'),
    ],
    string='Estado', default='recibida', required=True,
    )
    presupuesto = fields.Float(string='Presupuesto (€)')
    en_garantia = fields.Boolean(string='En garantía')
#Anxo Vázquez Lorenzo