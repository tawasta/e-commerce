from odoo import models


class PaymentTransaction(models.Model):
    _inherit = "payment.transaction"

    def _apply_updates(self, payment_data):
        # Only on the first processing (draft -> pending): the custom process
        # route is public and the same reference can be posted again
        is_first_processing = self.state == "draft"
        res = super()._apply_updates(payment_data)
        if not (
            is_first_processing
            and self.provider_code == "custom"
            and self.provider_id.auto_confirm == "allow"
        ):
            return res

        quotations = self.sale_order_ids.filtered(
            lambda order: order.state in ("draft", "sent")
        )
        # send_email: the order confirmation mail, as core sends on checkout.
        # Its template words the body by the order state, so it stays right
        # when sale.async_emails renders it later.
        quotations.with_context(send_email=True).action_confirm()
        return res
