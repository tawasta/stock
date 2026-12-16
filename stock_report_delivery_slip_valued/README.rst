.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=================================================
Delivery Slip with Prices as a Separate Print
=================================================

* Adds a second delivery slip print, "Delivery Slip (with prices)", that shows
  the unit prices, discounts, taxes and totals of the related sale order. The
  print is offered on outgoing deliveries only.
* The standard "Delivery Slip" print never shows prices
* Whether prices are shown depends only on the chosen print, not on the
  partner. The partner's "Valued picking" setting is hidden because it has no
  effect.
* Adds a third print, "Delivery Slip (with prices, no barcodes)", that shows
  the prices but hides the product barcode column
* The standard "Delivery Slip" and "Delivery Slip (with prices)" prints show
  product barcodes (from stock_report_delivery_slip_product_barcode)

Configuration
=============

* No configuration needed

Usage
=====

* Open a delivery order and choose Print > Delivery Slip for the slip
  without prices, Print > Delivery Slip (with prices) for the slip with
  prices, or Print > Delivery Slip (with prices, no barcodes) for the slip
  with prices but without the product barcode column

Known issues / Roadmap
======================
* The "Delivery Slip (with prices)" and "Delivery Slip (with prices, no
  barcodes)" prints only show prices when the transfer is in the Done state
  and is linked to a sale order. On transfers that are not yet done, or on
  deliveries without a related sale order, these prints look the same as the
  standard "Delivery Slip".
* The priced prints are offered on outgoing deliveries only, because the
  prices are read from the related sale order.
* The partner's "Valued picking" setting is hidden and has no effect: whether
  prices are printed depends only on the chosen print. The standard
  "Delivery Slip" print never shows prices, regardless of the partner.
* There are 6 finnish translations for template coming from stock_picking_report_valued.
  Need to be omitted from this module when OCA adds the translations to 
  stock_picking_report_valued.

Credits
=======

Contributors
------------

* Valtteri Lattu <valtteri.lattu@futural.fi>
* Joonas Lahtinen <joonas.lahtinen@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy.
