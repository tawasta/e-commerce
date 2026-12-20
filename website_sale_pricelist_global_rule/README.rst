.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=============================================
eCommerce: Global pricelist rules in the cart
=============================================

* Every cart change (adding a product, changing a quantity,
  removing a line) triggers repricing all cart lines if the cart's pricelist, or a
  pricelist it is based on, has global rules, provided by OCA
  module ``sale_pricelist_global_rule``'s "Global - Product template" and
  "Global - Product category" pricelist rules.

Configuration
=============
* Add global rules to the pricelist used by the customers using
  ``sale_pricelist_global_rule`` as usual.

Usage
=====
* Shop as usual: the cart shows the price for the cart's total quantity per
  product or category
* The shop and product pages still show the price for one unit or packaging, as the
  global rule's price depends on the whole cart

Known issues / Roadmap
======================
* Note that the module depends on 
  ``sale_pricelist_global_rule_recompute_button_visibility``, as it
  provides the means to check of whether the pricelist, or a pricelist it is
  based on, has global rules.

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
