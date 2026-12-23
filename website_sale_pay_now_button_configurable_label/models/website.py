from odoo import fields, models


class Website(models.Model):
    _inherit = "website"

    checkout_pay_now_button_label = fields.Char(
        string="Checkout Final Step Custom Label",
        translate=True,
        help="Custom label to replace the default 'Pay Now'.",
    )
