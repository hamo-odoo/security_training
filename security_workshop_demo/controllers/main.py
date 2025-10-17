import logging

from odoo import http
from odoo.http import request


class SecurityController(http.Controller):

    @http.route('/webhook/security_demo', type='json', auth='user', methods=['POST'])
    def webhook_security_demo(self):
        data = request.params

        if 'name' not in data or 'client_id' not in data:
            return {
                'status': 'error',
                'message': 'name or client id is missing'
            }

        name = data['name']
        client_id = data['client_id']
        security_demo = request.env['security.demo'].create({
            'name': name,
            'client_id': client_id,
        })

        endpoint = 'webhook_security_demo'
        message = f"Webhook processed: Record created with name={name}, client_id={client_id}"
        security_demo.log_message(endpoint, message)

        return {
            'status': 'success',
            'message': 'Record created and logged successfully.',
        }
