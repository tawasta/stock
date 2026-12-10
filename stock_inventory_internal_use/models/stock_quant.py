from odoo import api, fields, models


class StockQuant(models.Model):
    _inherit = "stock.quant"

    qty_to_remove = fields.Float(copy=False)

    @api.onchange("qty_to_remove")
    def onchange_qty_to_remove(self):
        if self.quantity - self.qty_to_remove < 0:
            inv_qty = 0
        else:
            inv_qty = self.quantity - self.qty_to_remove
        self.inventory_quantity = inv_qty

    def action_apply_inventory(self):
        res = super().action_apply_inventory()
        self.qty_to_remove = 0
        return res

    def action_clear_inventory_quantity(self):
        res = super().action_clear_inventory_quantity()
        self.qty_to_remove = 0
        return res

    def operation_quantities_decrease_internal(self):
        """Decrease quantity to be applied by one with each click."""
        if not self.inventory_quantity:
            self.write({"inventory_quantity": self.quantity})
        self.write({"inventory_quantity": self.inventory_quantity - 1})
