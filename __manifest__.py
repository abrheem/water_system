# -*- coding: utf-8 -*-
{
    'name': 'Water System',
    'version': '18.0.0.1',
    'author': 'ibrahem Bamoman',
    'website': '',
    'category': '',
    'depends': ['base','website', 'portal'],
    'data': [
        
        # Security
        'security/ir.model.access.csv',
        
        # Data
        'data/sequence_data.xml',
        
        # Views
        'views/water_menu.xml',
        'views/water_customers.xml',
        'views/water_meters.xml',
        'views/meters_readings.xml',
        'views/water_invoice.xml',
        'views/payments.xml',
        'views/maintenance.xml',
        # 'views/meters_readings.xml',
        
        
        # Report
        'report/report_system.xml',
    
        ],
    'demo': [],
    'application': True,
}
