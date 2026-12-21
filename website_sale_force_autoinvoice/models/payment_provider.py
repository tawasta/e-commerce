from odoo import fields, models


class PaymentProvider(models.Model):
    _inherit = "payment.provider"

    auto_confirm = fields.Selection(
        [("allow", "Allow"), ("not_allowed", "Not allowed")],
        default="not_allowed",
        help="Confirm the sales order and send the order confirmation email "
        "when the customer completes checkout with this provider, before the "
        "payment is received.",
    )

    auto_create_invoice = fields.Selection(
        [("allow", "Allow"), ("not_allowed", "Not allowed")],
        default="not_allowed",
        help="Also create a draft invoice when the order is confirmed "
        "automatically. Requires Auto Confirm.",
    )
