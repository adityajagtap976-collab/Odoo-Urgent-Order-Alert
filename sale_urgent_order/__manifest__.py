# pyright: reportUnusedExpression=false
{
    "name": "Sale Urgent Order",
    "summary": "Flag sales orders as urgent and notify the warehouse",
    "version": "18.0.1.0.0",
    "category": "Sales",
    "author": "Aditya Jagtap",
    "license": "LGPL-3",
    "depends": ["sale", "mail"],
    "data": [
        "data/mail_template.xml",
        "views/sale_order_views.xml",
    ],
    "installable": True,
    "application": False,
}
