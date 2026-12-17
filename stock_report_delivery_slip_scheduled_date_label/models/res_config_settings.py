from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    show_scheduled_date_on_delivery_slip = fields.Boolean(
        related="company_id.show_scheduled_date_on_delivery_slip",
        readonly=False,
    )
    delivery_slip_scheduled_date_label = fields.Char(
        related="company_id.delivery_slip_scheduled_date_label",
        readonly=False,
    )
