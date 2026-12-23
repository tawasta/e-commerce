from odoo.http import request

from odoo.addons.website_sale.controllers.main import WebsiteSale


class WebsiteSaleConfigurablePayNowLabel(WebsiteSale):
    def _get_shop_payment_values(self, order, **kwargs):
        values = super()._get_shop_payment_values(order, **kwargs)

        if (
            request.website.checkout_pay_now_button_label
            and len(request.website.checkout_pay_now_button_label.strip()) > 0
        ):
            values["submit_button_label"] = (
                request.website.checkout_pay_now_button_label
            )

        return values
