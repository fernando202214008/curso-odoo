# -*- coding: utf-8 -*-
# License AGPL -3.0 or later (http://www.gnu.org/licenses/agpl.html).

{
    'name': 'Grades Manager',
    'summary': 'Handles grades anong students and courses',
    'description': 'Manages outer grades and courses of the school',
    'author': 'Ferchocotero25',
    'category': 'Base',
    'version': '18.0.0.1',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/grades_course_views.xml',
        "views/res_partner_views.xml",
        'views/grades_manager_menus.xml',


    ],
    'license': 'AGPL-3',
    'application': True,
    'installable': True,
    'auto_install': False,
}