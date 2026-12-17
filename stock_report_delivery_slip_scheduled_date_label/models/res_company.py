from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    show_scheduled_date_on_delivery_slip = fields.Boolean(
        default=True,
        help="If enabled, the scheduled date and its label are printed on the "
        "delivery slip report. If disabled, they are hidden.",
    )
    delivery_slip_scheduled_date_label = fields.Char(
        translate=True,
        default="Shipping Date",
        help="The term used for the scheduled date label on the delivery slip "
        "report. This value is translatable per language.",
    )
