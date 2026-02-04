# -*- coding: utf-8 -*-
from odoo import models, fields, api


class EstimationProject(models.Model):
    _name = 'estimation.project'
    _description = 'Estimation Project'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    name = fields.Char(string='Project Name', required=True, tracking=True)
    code = fields.Char(string='Project Code', required=True, copy=False, readonly=True,
                       default='New', tracking=True)
    customer_id = fields.Many2one('res.partner', string='Customer', required=True,
                              tracking=True)
    subject = fields.Char(string='Subject', tracking=True)
    expiry_date = fields.Date(string='Expiry Date', tracking=True)
    assigned_to = fields.Many2one('res.users', string='Assigned to',
                                  default=lambda self: self.env.user, tracking=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('proposal_sent', 'Proposal Sent'),
        ('approved', 'Customer Approved'),
        ('final', 'Final'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', required=True, tracking=True)
    
    version_ids = fields.One2many('estimation.version', 'project_id', string='Versions')
    version_count = fields.Integer(string='Version Count', compute='_compute_version_count')
    
    attachment_ids = fields.Many2many('ir.attachment', 'estimation_project_attachment_rel',
                                      'project_id', 'attachment_id', string='BOQ & Documentation')
    
    notes = fields.Text(string='Notes')
    
    total_amount = fields.Monetary(string='Total Amount', compute='_compute_total_amount',
                                   store=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency',
                                  default=lambda self: self.env.company.currency_id)
    
    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', string='Company',
                                default=lambda self: self.env.company)

    @api.model
    def create(self, vals_list):
        """Override create to generate sequence code"""
        if isinstance(vals_list, dict):
            vals_list = [vals_list]
        
        for vals in vals_list:
            if vals.get('code', 'New') == 'New':
                vals['code'] = self.env['ir.sequence'].next_by_code('estimation.project') or 'New'
        return super(EstimationProject, self).create(vals_list)
    @api.depends('version_ids')
    def _compute_version_count(self):
        for record in self:
            record.version_count = len(record.version_ids)

    @api.depends('version_ids.total_amount')
    def _compute_total_amount(self):
        for record in self:
            latest_version = record.version_ids.filtered(lambda v: v.is_active).sorted('version_number', reverse=True)
            record.total_amount = latest_version[0].total_amount if latest_version else 0.0

    def action_view_versions(self):
        self.ensure_one()
        return {
            'name': 'Estimation Versions',
            'type': 'ir.actions.act_window',
            'res_model': 'estimation.version',
            'view_mode': 'list,form',
            'domain': [('project_id', '=', self.id)],
            'context': {'default_project_id': self.id}
        }

    def action_send_proposal(self):
        self.ensure_one()
        self.state = 'proposal_sent'

    def action_approve(self):
        self.ensure_one()
        self.state = 'approved'

    def action_finalize(self):
        self.ensure_one()
        self.state = 'final'

    def action_cancel(self):
        self.ensure_one()
        self.state = 'cancelled'

    def action_reset_to_draft(self):
        self.ensure_one()
        self.state = 'draft'

    def action_copy_project(self):
        self.ensure_one()
        new_project = self.copy({
            'name': self.name + ' (Copy)',
            'state': 'draft',
        })
        
        # Copy versions and their lines
        for version in self.version_ids:
            new_version = version.copy({
                'project_id': new_project.id,
            })
            
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'estimation.project',
            'res_id': new_project.id,
            'view_mode': 'form',
            'target': 'current',
        }
