.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

====================================
Inventory Count Sheet: Product Image
====================================

* Adds an image column to the inventory count sheet, before the product column.
* The image helps to recognise the product while counting. The cell is empty if
  the product has no image.
* Odoo does not resize GIF images, so the sheet shows a small PNG of the first
  frame of a GIF instead of the original file. Large GIF images would otherwise
  make the printed sheet end after a few pages.

Configuration
=============
\-

Usage
=====
* Open the stock quants in Inventory, select the rows to count and choose
  Print > Count Sheet.

Known issues / Roadmap
======================
* Images make the rows higher, so the printed sheet has more pages.

Credits
=======

Contributors
------------

* Valtteri Lattu <valtteri.lattu@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
