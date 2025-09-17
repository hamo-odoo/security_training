from odoo import fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    security_demo_attachment = fields.Many2one(
        'ir.attachment',
        compute=lambda self: self._compute_linked_attachment_id(
            "security_attachment_content", "security_demo_attachment"
        ),
        string="Security Demo Attachments",
        help="Attachments related to security demo.",
    )
    security_attachment_content = fields.Binary(
        string="Security Attachment", 
        help="Binary attachment for security demo"
    )

    def some_method(self):
        # code logic
        account = self.env['security.demo'].search([('user_id', '=', self.env.user.id)], limit=1)
        if account:
            try:
                self.security_demo_attachment = account.call_api()
            except ValueError:
                account.log_message("some_method", "Value error occurred")
            except Exception:
                # Log minimal info to avoid leaking sensitive data
                account.log_message("some_method", "Unexpected error")
                raise
