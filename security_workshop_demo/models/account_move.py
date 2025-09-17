from odoo import fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    security_demo_attachment = fields.Many2many(
        'ir.attachment',
        string="Security Demo Attachments",
        help="Attachments related to security demo.",
        compute="some_method",
    )

    def some_method(self):
        # code logic
        account = self.env['security.demo'].search([('user_id', '=', self.env.user.id)])
        if account:
            try:
                self.security_demo_attachment = account.call_api()
            except Exception as e:
                account.log_message("abcd", "something went")
