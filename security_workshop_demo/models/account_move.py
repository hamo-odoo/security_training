from odoo import fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    security_demo_attachment = fields.Many2one(
        comodel_name='ir.attachment',
        string="Security Demo Attachments",
        compute=lambda self: self._compute_linked_attachment_id('security_demo_attachment', 'security_demo_attachment_file'),
        depends=['security_demo_attachment_file'],
        help="Attachments related to security demo.",
    )
    security_demo_attachment_file = fields.Binary(
        attachment=True,
        string="Attachment File",
        copy=False,
    )

    def some_method(self):
        # code logic
        account = self.env['security.demo'].search([('user_id', '=', self.env.user.id)])
        if account:
            try:
                self.sudo().security_demo_attachment = account.call_api()
            except Exception as e:
                account.log_message("abcd", "something went")
