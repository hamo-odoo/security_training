import logging
import base64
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
        password=True,
        help="Secure access token for authentication"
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
        self.gc_error('security.demo')

    def gc_error(self, name):
        """Garbage collect old logs securely."""
        query = ("""
            DELETE FROM ir_logging
            WHERE create_date < (NOW() AT TIME ZONE 'UTC' - INTERVAL '7 DAYS')
              AND name = %s
        """)
        self.env.cr.execute(query, (name,))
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

        masked_token = '***' if self.access_token else 'None'
        message = _("OAuth setup with client_id=%s and access_token=%s") % (self.client_id, masked_token)

        self.log_message(endpoint, message)
        res = self._request(endpoint, {})
        return {
            'type': 'ir.actions.act_url',
            'url': res.get('url'),
            'target': 'new',
        }

    def call_api(self):
        self.ensure_one()
        endpoint = 'dummy1'

        safe_client_id = self.client_id[:8] + '***' if self.client_id else 'None'
        message = _("Record created with name=%s and client_id=%s") % (self.name, safe_client_id)

        self.log_message(endpoint, message)
        res = self._request(endpoint, {})
        
        data = res.get('data', b'')
        if isinstance(data, str):
            data = data.encode('utf-8')
        
        attachment = self.env['ir.attachment'].create({
            'name': 'attachment',
            'company_id': self.env.company.id,
            'datas': base64.b64encode(data) if data else False
        })
        if attachment:
            _logger.info("Attachment linked: %s", attachment.name)
        return attachment
