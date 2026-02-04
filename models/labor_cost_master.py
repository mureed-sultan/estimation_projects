# -*- coding: utf-8 -*-
from odoo import models, fields, api


class EstimationLaborCost(models.Model):
    _name = 'estimation.labor.cost'
    _description = 'Labor Cost Master'
    _order = 'name'

    name = fields.Char(string='Labor Type', required=True)
    code = fields.Char(string='Code', required=True)
    
    hourly_rate = fields.Monetary(string='Hourly Rate', required=True, currency_field='currency_id')
    
    currency_id = fields.Many2one('res.currency', string='Currency',
                                  default=lambda self: self.env.company.currency_id)
    
    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)
    
    company_id = fields.Many2one('res.company', string='Company',
                                default=lambda self: self.env.company)

    _sql_constraints = [
        ('code_unique', 'unique(code, company_id)', 'Labor code must be unique per company!'),
    ]
