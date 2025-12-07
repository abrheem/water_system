# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

class MetersReadings(models.Model):
    _name = 'meters.readings'  
    
    _description = 'Meters Readings' 
    
    ref = fields.Char(default='New', readonly=1)  #عملية(رقم )
    linked_counter = fields.Char(string='Linked Counter',default='Name', required=True) 
    prerioas_readings = fields.Float(string="Prerioas Readings")
    current_readings = fields.Float(string='Current Readings')  
    prerioas = fields.Float(string='Prerioas')  
    water_value = fields.Float(string='Water Value') 
    readings_date = fields.Date(string='Readings Date')  # التوقيع
    number_day = fields.Datetime(string='Number of days ')  # one2many
    responsidle = fields.Char(string='Responsidle')  
    consumption = fields.Float(string=' The Consumption', compute='_ccompute_consumption' )
    total_due = fields.Float(string=' The total_due', compute='_compute_total_due' )
    
    
    
    inverse_ids = fields.One2many('water.invoice', 'readings_id', string='Water Invoice')
    
    meters_id = fields.Many2one('water.meters', string='Meters Readings')
    
    
    @api.model
    def create(self, vals_list): #عملية(رقم التصنيع)
        res = super(MetersReadings, self).create(vals_list)
        if res.ref == 'New':
            res.ref = self.env['ir.sequence'].next_by_code('customers_seq')
        return res
    
    
    @api.depends('current_readings', 'prerioas_readings')
    def _ccompute_consumption(self):
            self.consumption = self.current_readings - self.prerioas_readings
    
            
    @api.depends('consumption', 'water_value','prerioas')
    def _compute_total_due(self):
            self.total_due = self.consumption + self.water_value + self.prerioas
            