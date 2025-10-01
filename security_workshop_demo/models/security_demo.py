import logging
import base64
from datetime import timedelta

from odoo import api, models, fields, _

_logger = logging.getLogger(__name__)


class SecurityDemo(models.Model):
    _name = 'security.demo'
    _description = "Security Demo"

    name = fields.Char(string="Name", required=True)

    client_id = fields.Char(
        string="Client ID",
    )

    access_token = fields.Char(
        string="Access Token",
    )

    user_id = fields.Many2one(
        'res.users',
        default=lambda self: self.env.user,
        string="User",
        readonly=True
    )

    def log_message(self, endpoint, message):
        self.env['ir.logging'].create({ 
            'name': 'security_demo',
            'type': 'server',
            'level': 'INFO',
            'dbname': self.env.cr.dbname,
            'message': message,
            'func': endpoint,
            'path': '',
            'line': 1,
        })

    @api.autovacuum
    def _gc_error(self):
        self.gc_error()

    def gc_error(self):
        """Garbage collect old logs securely."""
        cutoff = fields.Datetime.now() - timedelta(days=7)
        old_logs = self.search([('create_date', '<', cutoff)])
        if old_logs:
            old_logs.unlink()

    def _request(self, endpoint, params):
        """Dummy request handler (extend for real API calls)."""
        return {
            'status': 'success',
            'data': {},
        }

    def action_oauth(self):
        self.ensure_one()
        endpoint = 'oauth'

        message = _("OAuth setup with client_id=%s and access_token=%s") % (self.client_id, self.access_token)

        self.sudo().log_message(endpoint, message)
        res = self._request(endpoint, {})
        return {
            'type': 'ir.actions.act_url',
            'url': res.get('url'),
            'target': 'new',
        }

    def call_api(self):
        self.ensure_one()
        endpoint = 'dummy1'

        message = _("Record created with name=%s and client_id=%s") % (self.name, safe_client_id)

        self.sudo().log_message(endpoint, message)
        res = self._request(endpoint, {})
        attachment = self.env['ir.attachment'].create({
            'name': 'attachment',
            'company_id': account.company_ids.id,
            'datas':  base64.b64encode(res.get('data'))
        })
        if attachment:
            _logger.info("Attachment linked: %s", attachment.name)
        return attachment
