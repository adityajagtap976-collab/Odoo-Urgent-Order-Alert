from typing import Any, cast

from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_urgent = fields.Boolean(string="Urgent")

    def action_mark_urgent(self):
        template = cast(
            Any, self.env.ref("sale_urgent_order.email_template_urgent_order")
        )
        for order in self:
            order.is_urgent = True
            template.send_mail(order.id)
