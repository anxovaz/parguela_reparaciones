# from odoo import http


# class ParguelaReparaciones(http.Controller):
#     @http.route('/parguela_reparaciones/parguela_reparaciones', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/parguela_reparaciones/parguela_reparaciones/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('parguela_reparaciones.listing', {
#             'root': '/parguela_reparaciones/parguela_reparaciones',
#             'objects': http.request.env['parguela_reparaciones.parguela_reparaciones'].search([]),
#         })

#     @http.route('/parguela_reparaciones/parguela_reparaciones/objects/<model("parguela_reparaciones.parguela_reparaciones"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('parguela_reparaciones.object', {
#             'object': obj
#         })

