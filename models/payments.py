# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

class Payments(models.Model):
    _name = 'payments'  
    
    _description = 'Payments' 
    
    ref = fields.Char(default='New', readonly=1)  #عملية(رقم ) 
    subscriber = fields.Char(string='subscriber')  #يراجع
    associated_invoice = fields.Integer(string="Associated Invoice")# يراجع
    payments_method = fields.Integer(string='Payments Method')  
    paid_amount = fields.Char(string='Paid Amount')  
    payments_date = fields.Date(string='Payments Date')  
    
    invoice_id = fields.Many2one('water.invoice', string='Invoice')
    customers_id = fields.Many2one('water.customers', string='Customers')
    
    # @api.model
    # def create(self, vals_list): #عملية(رقم التصنيع)
    #     res = super(WaterCustomers, self).create(vals_list)
    #     if res.ref == 'New':
    #         res.ref = self.env['ir.sequence'].next_by_code('customers_seq')
    #     return res
    
    
    
