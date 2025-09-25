# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    "name": """Security Workshop""",
    "depends": [
        "base",
        "account"
    ],
    "description": """
        Security In Odoo
    """,
    "data": [
        'security/ir.model.access.csv',
        'security/security_workshop_demo_security.xml',
        'views/security_demo_views.xml',
    ],
    "application": True,
    "installable": True,
    "license": "LGPL-3",
}
