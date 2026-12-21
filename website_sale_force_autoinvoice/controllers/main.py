##############################################################################
#
#    Author: Futural Oy
#    Copyright 2018- Futural Oy (https://futural.fi)
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program. If not, see http://www.gnu.org/licenses/agpl.html
#
##############################################################################

from odoo import http
from odoo.http import request

from odoo.addons.website_sale.controllers.main import WebsiteSale


class WebsiteSale(WebsiteSale):
    @http.route()
    def shop_payment_confirmation(self, **post):
        """Create the invoice of the order before showing the confirmation page."""
        sale_order_id = request.session.get("sale_last_order_id")
        if sale_order_id:
            # sudo: the visitor may be public; the order id comes from the
            # server-side session, as in the core route
            order = request.env["sale.order"].sudo().browse(sale_order_id)
            # Only confirmed orders with something left to invoice: otherwise
            # _create_invoices() raises, e.g. when the page is reloaded
            if (
                order.invoice_status == "to invoice"
                and order.transaction_ids
                and order.transaction_ids[0].provider_id.auto_create_invoice == "allow"
            ):
                order._create_invoices()

        return super().shop_payment_confirmation(**post)
