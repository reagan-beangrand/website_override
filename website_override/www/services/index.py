import frappe

def get_context(context):
    context.add_breadcrumbs = True
    return context