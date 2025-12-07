# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

class WaterMeters(models.Model):
    _name = 'water.meters'  
    
    _description = 'Water Meters' 
    
    
    meters_number = fields.Char(string='Meters Number',default='Name', required=True) 
    # associated_client = fields.Integer(string="Client")
    installlation_date = fields.Date(string='Installlation Date ')  
    location = fields.Char(string='location')  # التوقيع
    status = fields.Selection(
        [
            ('active', 'Active'),
            ('disconnected', 'Disconnected'),
            
        ],default="active" ) 

    customers_id = fields.Many2one('water.customers', string='Linked Client')
    readings_ids = fields.One2many('meters.readings', 'meters_id', string='Riwayat Jual')
    

    
