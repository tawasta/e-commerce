import logging

from odoo import models
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class PaymentTransaction(models.Model):
    _inherit = "payment.transaction"

    def _apply_updates(self, payment_data):
        # Only on the first processing (draft -> pending) and from the browser
        # that created the transaction: the custom process route is public and
        # the reference can be guessed or posted again
        is_first_processing = self.state == "draft"
        res = super()._apply_updates(payment_data)
        if (
            is_first_processing
            and self.provider_code == "custom"
            and self.provider_id.auto_confirm == "allow"
            and self.env.context.get("force_autoinvoice_tx_id") == self.id
        ):
            self._auto_confirm_sale_orders()
        return res

    def _auto_confirm_sale_orders(self):
        """Confirm the quotations of the transaction and optionally invoice them.

        A business error does not undo the payment: the transaction stays
        pending, the error is noted on the order and staff finish it by hand.
        """
        self.ensure_one()
        quotations = self.sale_order_ids.filtered(
            lambda order: order.state in ("draft", "sent")
        )
        offered = quotations.filtered(self._is_provider_offered)
        if quotations - offered:
            _logger.warning(
                "Transaction %s: provider %s was not offered for orders %s, "
                "they are not confirmed automatically.",
                self.reference,
                self.provider_id.name,
                (quotations - offered).mapped("name"),
            )
        if not offered:
            return

        # send_email: the order confirmation mail, as core sends on checkout.
        # Its template words the body by the order state, so it stays right
        # when sale.async_emails renders it later.
        if not self._run_safely(
            offered, lambda: offered.with_context(send_email=True).action_confirm()
        ):
            return

        if self.provider_id.auto_create_invoice == "allow":
            self._run_safely(offered, lambda: self._create_draft_invoices(offered))

    def _is_provider_offered(self, order):
        """Return whether the payment form offered this provider for the order.

        Core accepts any provider id the browser sends, so a customer could
        otherwise pick an auto-confirm provider that is not meant for them.
        The values are taken from the order, as the payment form does, not
        from the transaction: its company follows the provider and its amount
        comes from the browser.
        """
        user = self.env.user
        partner = order.partner_id if user._is_public() else user.partner_id
        website = order.website_id or self.env["website"].get_current_website()
        providers = self.env["payment.provider"]._get_compatible_providers(
            order.company_id.id,
            partner.id,
            order.amount_total,
            currency_id=order.currency_id.id,
            sale_order_id=order.id,
            website_id=website.id,
        )
        return self.provider_id in providers

    def _create_draft_invoices(self, orders):
        for order in orders:
            # The reference the customer pays with. Core sets it only in
            # post-processing, after the invoice would have copied it.
            order.reference = self._compute_sale_order_reference(order)
        # Not raising: lines invoiced on delivery have nothing to invoice yet
        orders.with_context(raise_if_nothing_to_invoice=False)._create_invoices()

    def _run_safely(self, orders, action):
        """Run the action in a savepoint and note a business error on the orders.

        :return: whether the action succeeded
        """
        try:
            with self.env.cr.savepoint():
                action()
        except UserError as error:
            _logger.warning(
                "Transaction %s: automatic processing failed: %s",
                self.reference,
                error,
                exc_info=True,
            )
            # OdooBot as author: the visitor may be the public user
            author = self.env.ref("base.partner_root")
            for order in orders:
                order.message_post(
                    body=self.env._(
                        "Automatic confirmation or invoicing failed: %(error)s",
                        error=error.args[0],
                    ),
                    author_id=author.id,
                )
            return False
        return True
