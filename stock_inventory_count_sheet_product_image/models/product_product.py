from odoo import models
from odoo.tools.image import (
    FILETYPE_BASE64_MAGICWORD,
    base64_to_image,
    image_to_base64,
)

COUNT_SHEET_IMAGE_SIZE = (128, 128)


class ProductProduct(models.Model):
    _inherit = "product.product"

    def _get_count_sheet_image(self):
        """Return the product image of the inventory count sheet, base64 encoded.

        Odoo does not resize GIF images, so the image_128 of a GIF is the original
        file, up to megabytes. Embedded in a count sheet of hundreds of lines they
        make wkhtmltopdf drop the end of the PDF, so a GIF is shrunk to a PNG of
        its first frame.
        """
        self.ensure_one()
        image = self.image_128
        if not image or FILETYPE_BASE64_MAGICWORD.get(image[:1]) != "gif":
            return image
        thumbnail = base64_to_image(image)
        thumbnail.thumbnail(COUNT_SHEET_IMAGE_SIZE)
        return image_to_base64(thumbnail, "PNG")
