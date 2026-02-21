import frappe

sitemap = 1

def get_context(context):
    context.add_breadcrumbs = True
    return context