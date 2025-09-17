import logging
import base64
from odoo import api, models, fields, _
from marksafe import Markup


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
        self.env.cr.commit()

    @api.autovacuum
    def _gc_error(self):
        self.gc_error('security.demo')

    def gc_error(self, name):
        """Garbage collect old logs securely."""
        delete_date = fields.Date.today() - timedelta(days=-7)
        self.env['ir.logging'].search(
                ('create_date','<',delete_date),
                ('name','=',name)
        ).unlink()
        _logger.info("GC'd %d security error logger entries", self.env.cr.rowcount)

    def _request(self, endpoint, params):
        """Dummy request handler (extend for real API calls)."""
        return {
            'status': 'success',
            'data': {},
        }

    def action_oauth(self):
        self.ensure_one()
        endpoint = 'oauth'

        message = Markup("OAuth setup with client_id={client_id} and access_token={access_token}").format(
                client_id = self.client_id,
                access_token = self.access_token
            )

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

        message = Markup("Record created with name={name} and client_id={safe_client_id}").format(
                name = self.name,
                safe_client_id = self.client_id
            )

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
