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

from odoo.addons.payment.controllers.post_processing import PaymentPostProcessing
from odoo.addons.payment_custom.controllers.main import CustomController


class CustomController(CustomController):
    @http.route()
    def custom_process_transaction(self, **post):
        """Safety measure to allow auto-confirm only for the transaction of this
        browser.

        The route is public and finds the transaction by the posted, guessable
        reference. The session holds the transaction the visitor created
        themselves, so only that one may confirm its orders.
        """
        request.update_context(
            force_autoinvoice_tx_id=request.session.get(
                PaymentPostProcessing.MONITORED_TX_ID_KEY
            )
        )
        return super().custom_process_transaction(**post)
