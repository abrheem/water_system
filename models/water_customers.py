# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

class WaterCustomers(models.Model):
    _name = 'water.customers'  
    
    _description = 'Water Customers' 
    
    ref = fields.Char(default='New', readonly=1)  #عملية(رقم )
    customer_name = fields.Char(string='Customer Name',default='Name', required=True) 
    registration = fields.Integer(string="ID / Registration Number")
    phone_number = fields.Integer(string='Phone Number ')  
    address = fields.Char(string='The Address')  # التوقيع
    # counter_number = fields.Integer(string='Counter Number ')  # one2many
    subscription_date = fields.Date(string='Subscription Date ')  
    

    meters_ids = fields.One2many('water.meters','customers_id', string='Water Mmeters')
    invoice_ids = fields.One2many('water.invoice','customers_id', string='Water Mmeters')
    payments_ids = fields.One2many('payments','customers_id', string='Payments')
    maintenance_ids = fields.One2many('maintenance','customers_id', string='Maintenance')
    
    
    @api.model
    def create(self, vals_list): #عملية(رقم التصنيع)
        res = super(WaterCustomers, self).create(vals_list)
        if res.ref == 'New':
            res.ref = self.env['ir.sequence'].next_by_code('customers_seq')
        return res
    
    
    
