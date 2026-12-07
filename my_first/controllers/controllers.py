# -*- coding: utf-8 -*-
# from odoo import http


# class MyFirst(http.Controller):
#     @http.route('/my_first/my_first', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/my_first/my_first/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('my_first.listing', {
#             'root': '/my_first/my_first',
#             'objects': http.request.env['my_first.my_first'].search([]),
#         })

#     @http.route('/my_first/my_first/objects/<model("my_first.my_first"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('my_first.object', {
#             'object': obj
#         })

