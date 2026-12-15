# from odoo import models, fields, api


# class parguela_reparaciones(models.Model):
#     _name = 'parguela_reparaciones.parguela_reparaciones'
#     _description = 'parguela_reparaciones.parguela_reparaciones'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

