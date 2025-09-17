import logging

from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class SecurityController(http.Controller):

    # we can first hash string.
    def _hash_string(self, message):
        return message

    @http.route('/webhook/security_demo',type='json', auth='public', methods=['POST'])
    def webhook_security_demo(self):
        data = request.params
        name = data.get('name', '')
        client_id = data.get('client_id', '')

        access_token = self._hash_string(data.get('access_token', ''))
        security_demo = request.env['security.demo'].sudo().create({
            'name': name,
            'client_id': client_id,
            'access_token': access_token,
        })

        endpoint = 'webhook_security_demo'
        message = f"Webhook processed: Record created with name={name}, client_id={client_id}"
        log_result = security_demo.sudo().log_message(endpoint, message)

        return{
            'status': 'success',
            'message': 'Record created and logged successfully.',
            'log': log_result
        }
