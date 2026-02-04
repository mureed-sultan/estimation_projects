# -*- coding: utf-8 -*-
from odoo import models, fields, api


class EstimationConfig(models.TransientModel):
    _inherit = 'res.config.settings'

    default_estimation_validity_days = fields.Integer(
        string='Default Estimation Validity (Days)',
        default=30,
        config_parameter='estimation_projects.default_validity_days'
    )
    
    auto_create_category_lines = fields.Boolean(
        string='Auto Create Category Lines',
        default=True,
        config_parameter='estimation_projects.auto_create_category_lines',
        help='Automatically create estimation lines from budget categories'
    )
    
    estimation_sequence_prefix = fields.Char(
        string='Estimation Sequence Prefix',
        default='E25-',
        config_parameter='estimation_projects.sequence_prefix'
    )
