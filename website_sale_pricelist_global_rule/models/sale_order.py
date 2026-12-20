from odoo import models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def _verify_cart_after_update(self):
        # A global rule's price depends on the whole cart's quantity, but a cart
        # change only reprices the changed line. Reprice before super() so the
        # shipping cost is computed from the new prices. _recompute_prices() also
        # lets sale_loyalty rebuild its rewards afterwards.
        if self.has_pricelist_global:
            self._recompute_prices()
        return super()._verify_cart_after_update()
