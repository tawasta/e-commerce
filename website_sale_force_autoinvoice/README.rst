.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=====================================================
eCommerce: Auto-confirm / Auto-invoice Website Orders
=====================================================

* Enable autoconfirm and autoinvoice on quotations created from
  webshop.
* Intended for situations where you want e.g. orders that will be paid
  by invoice have their Sale Orders immediately get confirmed (and optionally
  also their draft invoice generated)

Configuration
=============

Go to Website -> Configuration -> eCommerce -> Payment Providers and open a
custom provider (e.g. Wire Transfer). Two new settings are available there;
other providers do not show them:

* **Auto Confirm**: when allowed, a custom provider (e.g. wire transfer)
  confirms the sales order when the customer completes checkout with it,
  and the order confirmation email is sent.

  * The email template that gets sent upon order confirmation can be
    chosen in Website -> Configuration -> Settings -> Order Confirmation
    -> Email.

* **Auto Create Invoice**: shown once Auto Confirm is allowed. When allowed,
  a draft invoice is also created for the order when it is confirmed. Products
  invoiced on delivered quantities are invoiced later as usual. For card
  and other online providers use Sales -> Configuration -> Settings ->
  Automatic Invoice instead.

Usage
=====

* Place an order in Odoo website shop as usual. The order gets the extra
  processing steps the selected payment provider has configured.
* If confirmation or invoicing fails for whatever reason (e.g. no sales journal),
  the payment stays pending and the error is noted on the order for staff
  to finish it.

Known issues / Roadmap
======================
\-

Credits
=======

Contributors
------------

* Aleksi Savijoki <aleksi.savijoki@futural.fi>
* Valtteri Lattu <valtteri.lattu@futural.fi>
* Timo Talvitie <timo.talvitie@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
