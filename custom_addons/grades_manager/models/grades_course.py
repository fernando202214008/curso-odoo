from odoo import models, fields

class Course(models.Model):
    _name = 'grades.course'
    _description = 'Grades course'

    name = fields.Char(string= 'Name')
    student_quantity = fields.Integer(string= 'Student Quantity')
    greads_average = fields.Float(string= 'Greads Average')
    description = fields.Text(string= 'Description')
    is_active = fields.Boolean(string= 'Is Active')
    course_start = fields.Date(string= 'Course Start Date')
    end_course = fields.Date(string='course end')
    last_evaluation_date =fields.Datetime(string  = 'Last Evaluation Date')
    course_image = fields.Binary(string= 'Course Image')
    course_shift = fields.Selection([('day','Day'), ('night','Night')], string= 'Course Shift')

