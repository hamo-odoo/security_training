import logging

from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class SecurityController(http.Controller):

    @http.route('/webhook/security_demo',type='json', auth='user', methods=['POST'])
    def webhook_security_demo(self):
        data = request.params
        security_demo = request.env['security.demo'].sudo().create(data)

        endpoint = 'webhook_security_demo'
        message = f"(Webhook processed: Record created with name=%s, client_id=%s) % (self.name, self.client_id)"
        log_result = security_demo.log_message(endpoint, message)

        return{
            'status': 'success',
            'message': 'Record created and logged successfully.',
            'log': log_result
        }
