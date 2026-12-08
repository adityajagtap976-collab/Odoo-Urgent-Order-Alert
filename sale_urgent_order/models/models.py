from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_urgent = fields.Boolean(string="Urgent")

    def action_mark_urgent(self):
        for order in self:
            order.is_urgent = True
