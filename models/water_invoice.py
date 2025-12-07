# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

class WaterInvoice(models.Model):
    _name = 'water.invoice'  
    
    _description = 'Water Invoice' 
    
    ref = fields.Char(default='invoices New', readonly=1)  #عملية(رقم )
    associated_reading = fields.Integer(string="Prerioas Readings")#يراجع
    additional_fees = fields.Integer(string='Additional Fees')  
    # total_due = fields.Integer(string='Total Due')  # يرا
    release_date = fields.Date(string='Release Date')  #
    date_due = fields.Date(string='Date Due')  # 
    # consumption_value = fields.Integer(string=' The Consumption', compute='_ccompute_consumption' ) #يراجع
    status = fields.Selection(
        [
            ('paid', 'Paid'),
            ('un_paid', 'Un Paid'),
            
        ],default="paid" )
    

    customers_id = fields.Many2one('water.customers', string='Water Customers')
    readings_id = fields.Many2one('meters.readings', string='Linked Readings')
    payments_ids = fields.One2many('payments', 'invoice_id', string='Payment')
    
    
    @api.model
    def create(self, vals_list): #عملية(رقم التصنيع)
        res = super(WaterInvoice, self).create(vals_list)
        if res.ref == 'invoices New':
            res.ref = self.env['ir.sequence'].next_by_code('customers_seq')
        return res
    
    # def _ccompute_consumption(self):
    #     for readings in self:
    #         readings.consumption = readings.current_readings - readings.prerioas_readings
    
    