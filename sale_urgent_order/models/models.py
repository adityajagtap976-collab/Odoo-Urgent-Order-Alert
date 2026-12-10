from typing import Any, cast

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_urgent = fields.Boolean(string="Urgent")

    def action_mark_urgent(self):
        self.write({"is_urgent": True})

    def write(self, vals):
        if "is_urgent" in vals and not vals["is_urgent"]:
            is_manager = cast(Any, self.env.user).has_group(
                "sales_team.group_sale_manager"
            )
            if not is_manager and any(order.is_urgent for order in self):
                raise UserError(_("Only Sales Managers can remove the Urgent flag."))

        orders_to_email = []
        if vals.get("is_urgent"):
            for order in self:
                if not order.is_urgent:
                    orders_to_email.append(order)

        result = super().write(vals)

        for order in orders_to_email:
            order._send_urgent_email()

        return result

    @api.model_create_multi
    def create(self, vals_list):
        orders = super().create(vals_list)
        for order in orders:
            if order.is_urgent:
                order._send_urgent_email()
        return orders

    def _send_urgent_email(self):
        template = cast(
            Any, self.env.ref("sale_urgent_order.email_template_urgent_order")
        )
        for order in self:
            template.send_mail(order.id)
