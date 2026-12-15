from odoo import fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    edi_shipping_package = fields.Selection(
        [
            ("BX", "BX"),
            ("MLA", "MLA"),
            ("KEU", "KEU"),
            ("FIN", "FIN"),
            ("CFI", "CFI"),
            ("KFI", "KFI"),
            ("FI2", "FI2"),
            ("FI3", "FI3"),
            ("EUR", "EUR"),
            ("EU2", "EU2"),
            ("EU3", "EU3"),
            ("CEU", "CEU"),
            ("CML", "CML"),
        ],
        string="Package Type",
        copy=False,
    )
    edi_shipping_volume = fields.Float(string="Shipping Volume", copy=False)
    edi_shipping_weight = fields.Float(string="Shipping Weight", copy=False)
