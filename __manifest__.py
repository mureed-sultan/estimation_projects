# -*- coding: utf-8 -*-
{
    'name': 'AICCO Estimation Projects',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'summary': 'Manage Project Estimation and Quotations',
    'description': """
        AICCO Estimation Projects Management
        =====================================
        * Create and manage estimation projects
        * Multiple estimation versions
        * Budget categories configuration
        * Material, Labor, Equipment costing
        * Estimation approval workflow
        * Customer proposal management
    """,
    'author': 'AICCO',
    'website': 'https://www.aicco.com',
    'depends': ['base', 'mail', 'product'],
    'data': [
        'security/estimation_security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'data/demo_data.xml',
        'views/estimation_project_views.xml',
        'views/estimation_version_views.xml',
        'views/estimation_line_views.xml',
        'views/budget_category_views.xml',
        'views/labor_cost_master_views.xml',
        'views/estimation_config_views.xml',
        'views/menu_views.xml',
        'reports/estimation_report.xml',
        'reports/estimation_report_template.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
