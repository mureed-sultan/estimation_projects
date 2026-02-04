# -*- coding: utf-8 -*-
from odoo import models, fields, api


class EstimationBudgetCategory(models.Model):
    _name = 'estimation.budget.category'
    _description = 'Budget Category'
    _order = 'sequence, name'

    name = fields.Char(string='Category Name', required=True)
    code = fields.Char(string='Category Code', required=True)
    sequence = fields.Integer(string='Sequence', default=10)
    
    category_type = fields.Selection([
        ('material', 'Material'),
        ('labor', 'Labor'),
        ('equipment', 'Equipment'),
        ('subcontracting', 'Subcontracting'),
        ('sundry', 'Sundry'),
    ], string='Category Type', required=True)
    
    percentage = fields.Float(string='Default Percentage %', default=0.0,
                             help='Default percentage markup for this category')
    
    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)
    
    company_id = fields.Many2one('res.company', string='Company',
                                default=lambda self: self.env.company)

    _sql_constraints = [
        ('code_unique', 'unique(code, company_id)', 'Category code must be unique per company!'),
    ]
