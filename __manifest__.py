{
'name': 'ParguelaPlus Reparaciones',
'summary': 'Registro de los equipos que entran al taller',
'author': 'Anxo Vázquez Lorenzo',
'category': 'Services',
'version': '19.0.1.0.0',
'license': 'LGPL-3',
'depends': ['base'],
'data': [
'security/ir.model.access.csv', #descomento esto
'views/views.xml',
'views/templates.xml',
],
'demo': [
'demo/demo.xml',
],
'application': True,
}

