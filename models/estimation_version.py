# -*- coding: utf-8 -*-
from odoo import models, fields, api


class EstimationVersion(models.Model):
    _name = 'estimation.version'
    _description = 'Estimation Version'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'version_number desc'

    name = fields.Char(string='Version Name', compute='_compute_name', store=True)
    project_id = fields.Many2one('estimation.project', string='Project', required=True,
                                 ondelete='cascade', tracking=True)
    version_number = fields.Integer(string='Version Number', default=1, tracking=True)
    version_code = fields.Char(string='Version Code', compute='_compute_version_code', store=True)
    
    is_active = fields.Boolean(string='Active Version', default=True, tracking=True)
    
    estimation_line_ids = fields.One2many('estimation.line', 'version_id', string='Estimation Lines')
    
    # Summary fields by category
    material_total = fields.Monetary(string='Material Total', compute='_compute_category_totals',
                                     store=True, currency_field='currency_id')
    labor_total = fields.Monetary(string='Labor Total', compute='_compute_category_totals',
                                  store=True, currency_field='currency_id')
    equipment_total = fields.Monetary(string='Equipment Total', compute='_compute_category_totals',
                                      store=True, currency_field='currency_id')
    subcontracting_total = fields.Monetary(string='Subcontracting Total', compute='_compute_category_totals',
                                          store=True, currency_field='currency_id')
    sundry_total = fields.Monetary(string='Sundry Total', compute='_compute_category_totals',
                                   store=True, currency_field='currency_id')
    
    total_amount = fields.Monetary(string='Total Amount', compute='_compute_total_amount',
                                   store=True, currency_field='currency_id')
    
    currency_id = fields.Many2one('res.currency', string='Currency',
                                  default=lambda self: self.env.company.currency_id)
    
    notes = fields.Text(string='Version Notes')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
    ], string='Status', default='draft', tracking=True)
    
    company_id = fields.Many2one('res.company', string='Company',
                                default=lambda self: self.env.company)

    @api.depends('project_id', 'version_number')
    def _compute_name(self):
        for record in self:
            if record.project_id:
                record.name = f"{record.project_id.code} - V{record.version_number}"
            else:
                record.name = f"Version {record.version_number}"

    @api.depends('project_id.code', 'version_number')
    def _compute_version_code(self):
        for record in self:
            if record.project_id and record.project_id.code:
                record.version_code = f"VE{record.project_id.code[1:]}.{str(record.version_number).zfill(5)}-01"
            else:
                record.version_code = f"V{record.version_number}"

    @api.depends('estimation_line_ids.total_cost', 'estimation_line_ids.budget_category_id')
    def _compute_category_totals(self):
        for record in self:
            record.material_total = sum(record.estimation_line_ids.filtered(
                lambda l: l.budget_category_id.category_type == 'material').mapped('total_cost'))
            record.labor_total = sum(record.estimation_line_ids.filtered(
                lambda l: l.budget_category_id.category_type == 'labor').mapped('total_cost'))
            record.equipment_total = sum(record.estimation_line_ids.filtered(
                lambda l: l.budget_category_id.category_type == 'equipment').mapped('total_cost'))
            record.subcontracting_total = sum(record.estimation_line_ids.filtered(
                lambda l: l.budget_category_id.category_type == 'subcontracting').mapped('total_cost'))
            record.sundry_total = sum(record.estimation_line_ids.filtered(
                lambda l: l.budget_category_id.category_type == 'sundry').mapped('total_cost'))

    @api.depends('estimation_line_ids.total_cost')
    def _compute_total_amount(self):
        for record in self:
            record.total_amount = sum(record.estimation_line_ids.mapped('total_cost'))
    
    @api.model
    def create(self, vals_list):
        """Override create to auto-increment version number"""
        if isinstance(vals_list, dict):
            vals_list = [vals_list]
        
        for vals in vals_list:
            if vals.get('project_id'):
                project = self.env['estimation.project'].browse(vals['project_id'])
                existing_versions = self.search([('project_id', '=', vals['project_id'])], order='version_number desc', limit=1)
                if existing_versions:
                    vals['version_number'] = existing_versions.version_number + 1
        return super(EstimationVersion, self).create(vals_list)

    def action_create_lines_from_categories(self):
        """Create estimation lines from budget categories"""
        self.ensure_one()
        categories = self.env['estimation.budget.category'].search([])
        
        for category in categories:
            existing = self.estimation_line_ids.filtered(lambda l: l.budget_category_id == category)
            if not existing:
                self.env['estimation.line'].create({
                    'version_id': self.id,
                    'budget_category_id': category.id,
                    'description': category.name,
                    'quantity': 1,
                    'unit_cost': 0,
                })

    def action_submit(self):
        self.ensure_one()
        self.state = 'submitted'

    def action_approve(self):
        self.ensure_one()
        self.state = 'approved'

    def action_reset_to_draft(self):
        self.ensure_one()
        self.state = 'draft'

    def action_print_estimation(self):
        self.ensure_one()
        return self.env.ref('estimation_projects.action_report_estimation').report_action(self)
