.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

====================================
Delivery Slip Scheduled Date Label
====================================

Rename the label name the scheduled date (shipping date) on the delivery slip. 
Also allows hiding/showing the field by configuration.


Configuration
=============
Go to *Inventory > Configuration > Settings* and use the *Delivery Slip
Scheduled Date* setting:

* Tick the checkbox to show the scheduled date and label, untick it to hide
  both.
* When shown, set the *Label* text input to whatever term you want printed
  instead of the default "Shipping Date".

Usage
=====
Print a Delivery Slip. The scheduled date block is shown or hidden according to
the setting, and its label uses the configured term.

Known issues / Roadmap
======================
* Uses res.company instead of ir.config_param, because the label field needs to be 
translatable. This means that the setting is per company, not global.

Credits
=======

Contributors
------------

* Joonas Lahtinen <joonas.lahtinen@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
