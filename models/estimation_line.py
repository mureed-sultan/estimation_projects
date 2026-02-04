# -*- coding: utf-8 -*-
from odoo import models, fields, api


class EstimationLine(models.Model):
    _name = 'estimation.line'
    _description = 'Estimation Line'
    _order = 'sequence, id'

    sequence = fields.Integer(string='Sequence', default=10)
    version_id = fields.Many2one('estimation.version', string='Version', required=True, ondelete='cascade')
    project_id = fields.Many2one('estimation.project', related='version_id.project_id', store=True, string='Project')
    
    budget_category_id = fields.Many2one('estimation.budget.category', string='Budget Category', required=True)
    # category_type = fields.Selection(related='budget_category_id.category_type', store=True, string='Category Type')
    category_type = fields.Selection(related='budget_category_id.category_type', 
                                 string='Category Type', store=True)
    description = fields.Text(string='Description', required=True)
    supplier_id = fields.Many2one('res.partner', string='Supplier')
    
    # For Labor type
    labor_cost_master_id = fields.Many2one('estimation.labor.cost', string='Labor Type')
    hours = fields.Float(string='Hours', default=0.0)
    labor_rate = fields.Monetary(string='Rate per Hour', currency_field='currency_id')
    
    # For Material/Equipment
    product_id = fields.Many2one('product.product', string='Product')
    quantity = fields.Float(string='Quantity', default=1.0, required=True)
    unit_cost = fields.Monetary(string='Unit Cost', currency_field='currency_id', required=True)
    
    total_cost = fields.Monetary(string='Total Cost', compute='_compute_total_cost',
                                 store=True, currency_field='currency_id')
    
    currency_id = fields.Many2one('res.currency', string='Currency',
                                  default=lambda self: self.env.company.currency_id)
    
    notes = fields.Text(string='Notes')
    
    company_id = fields.Many2one('res.company', string='Company',
                                default=lambda self: self.env.company)

    @api.depends('quantity', 'unit_cost', 'hours', 'labor_rate', 'category_type')
    def _compute_total_cost(self):
        for record in self:
            if record.category_type == 'labor' and record.hours and record.labor_rate:
                record.total_cost = record.hours * record.labor_rate
            else:
                record.total_cost = record.quantity * record.unit_cost

    @api.onchange('labor_cost_master_id')
    def _onchange_labor_cost_master(self):
        if self.labor_cost_master_id:
            self.labor_rate = self.labor_cost_master_id.hourly_rate
            self.description = self.labor_cost_master_id.name

    @api.onchange('product_id')
    def _onchange_product(self):
        if self.product_id:
            self.unit_cost = self.product_id.standard_price
            self.description = self.product_id.name

    @api.onchange('budget_category_id')
    def _onchange_budget_category(self):
        if self.budget_category_id and not self.description:
            self.description = self.budget_category_id.name
