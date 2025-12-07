# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

class Maintenance(models.Model):
    _name = 'maintenance'  
    
    _description = 'Maintenance' 
    
    order_numder = fields.Char(default='Order Numder 1212', readonly=1)  #يراجع
    client = fields.Char(string='subscriber')  
    description = fields.Char(string='Description')  
    thecase = fields.Char(string='Thecase')  
    constrution_date = fields.Date(string='Constrution Date') 
    processing_date = fields.Date(string='The Processing') 
    type_of_communlcation = fields.Selection(
        [
            ('malfunction', 'Malfunction'),
            ('leakage', 'Leakage'),
            ('other', 'Other'),
            
        ],default="malfunction" ) 
    
    customers_id = fields.Many2one('water.customers', string='customers')
 
    
    # subscriber_ids = fields.One2many('toko.struk', 'pegawai_id', string='Riwayat Jual')
    # meters_ids = fields.One2many('water.meters', 'customers_id')
