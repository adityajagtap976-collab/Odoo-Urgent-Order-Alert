from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_urgent = fields.Boolean(string="Urgent")

    def action_mark_urgent(self):
        for order in self:
            order.is_urgent = True


class MyFirst(models.Model):
    _name = "my_first.my_first"
    _description = "My First"

    name = fields.Char()
    value = fields.Integer(default=0)
    value2 = fields.Integer(default=0)
