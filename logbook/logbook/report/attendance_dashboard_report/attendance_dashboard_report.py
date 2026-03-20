# Copyright (c) 2026, Dux Digitech and contributors
# For license information, please see license.txt

# import frappe

import frappe

def execute(filters=None):

    columns = [
        {"label": "ID", "fieldname": "name", "width": 200},
        {"label": "Date", "fieldname": "date", "width": 120},
        {"label": "Check In", "fieldname": "check_in", "width": 120},
    ]

    data = frappe.db.get_all(
        "Attendance Log",
        fields=["name","date","check_in"]
    )

    return columns, data

