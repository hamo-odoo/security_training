from odoo import fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    security_demo_attachment = fields.Many2many(
        'ir.attachment',
        string="Security Demo Attachments",
        help="Attachments related to security demo.",
        group="base.group_user"
    )

    # assuming this is intenstionally public method.
    def some_method(self):
        # code logic
        account = self.env['security.demo'].sudo().search([('user_id', '=', self.env.user.id)])
        if len(account) == 1:
            try:
                # call_api is ensure_one
                self.sudo().security_demo_attachment = account.call_api()
            except Exception as e:
                account.sudo().log_message("abcd", "something went")
        else:
            print('do something else in case of multiple recrods')
