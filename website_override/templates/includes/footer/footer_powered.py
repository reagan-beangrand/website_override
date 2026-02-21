import frappe
import datetime
def get_context(context):
    context.current_year = frappe.utils.nowdate().split("-")[0]
    return context