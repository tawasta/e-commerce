.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

==================================================
eCommerce: Configurable Label for 'Pay Now' Button
==================================================

* Adds option to set a custom text for the button that is not editable
  with frontend editor or via backend Views menu


Configuration
=============
* Go to the website configuration form view, and set the new "Checkout Final Step Custom Label" field.
* Remember to translate, and in case of multiwebsite, set separately for each website

Usage
=====
* Proceed to final step of checkout, and the new button label is shown

Known issues / Roadmap
======================
* Consider supporting separate labels per payment provider
* Note that the label is not used for free (zero-amount) orders: Odoo shows its own
  "Confirm Order" button for them

Credits
=======

Contributors
------------

* Timo Talvitie <timo.talvitie@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
