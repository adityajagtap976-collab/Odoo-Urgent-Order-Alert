# Sale Urgent Order

**An Odoo 18 add-on that lets sales teams flag rush orders, alerts the warehouse automatically, and restricts who can clear the flag.**

![Odoo 18.0](https://img.shields.io/badge/Odoo-18.0%20Community-714B67)
![License: LGPL-3](https://img.shields.io/badge/license-LGPL--3-blue)
![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB)

---

## The problem

In a busy sales operation, rush orders look identical to every other order. The warehouse finds out late, or only when someone walks over to tell them, and nothing stops a salesperson from quietly removing a rush flag to hide a mistake.

## The solution

`sale_urgent_order` adds an **Urgent** flag to sales orders and builds the whole workflow around it:

| Capability | What it does |
|---|---|
| **Urgent flag** | A checkbox on the sales order form, placed directly under the customer. |
| **One-click button** | A **Mark Urgent** button in the form header. It disappears once the order is urgent. |
| **Warehouse alert** | An email is queued the moment an order becomes urgent, no matter how it was flagged (button, checkbox, or a new order created already urgent). |
| **Visual highlight** | Urgent rows appear in red in both the **Quotations** and **Orders** lists. |
| **Quick filter** | An **Urgent** entry in the search filters shows only flagged orders. |
| **Controlled removal** | Only Sales Managers can clear the flag. Other users get a clear error and nothing is saved. |

## How it behaves

- **One email per event.** The alert fires only when an order changes from *not urgent* to *urgent*. Re-saving an already urgent order sends nothing.
- **Every path is covered.** Ticking the checkbox, clicking the button, and creating a new urgent order all trigger the same alert, because the logic sits on the model rather than on the button.
- **Security is enforced on the server.** The manager-only rule is checked in Python when the order is saved, not just hidden in the interface, so it cannot be bypassed by editing a form, importing a file, or calling the API.

## Permissions

| User | Mark an order urgent | Remove the urgent flag |
|---|---|---|
| Sales: User (own or all documents) | Yes | No |
| Sales: Administrator (`sales_team.group_sale_manager`) | Yes | Yes |

## Requirements

| Requirement | Version |
|---|---|
| Odoo | 18.0 (Community) |
| Python | 3.12 |
| PostgreSQL | 16 or newer |
| Odoo modules | `sale`, `mail` |

> Tested on Odoo 18.0 Community. Other versions and the Enterprise edition have not been tested.

## Installation

1. Clone the repository somewhere your Odoo server can read it:

   ```bash
   git clone https://github.com/adityajagtap976-collab/Odoo-Urgent-Order-Alert.git
   ```

2. Add the cloned folder to `addons_path` in your Odoo configuration file:

   ```ini
   addons_path = /path/to/odoo/addons,/path/to/Odoo-Urgent-Order-Alert
   ```

3. Restart the Odoo server.
4. Activate **Developer Mode**, open **Apps**, and click **Update Apps List**.
5. Search for **Sale Urgent Order** and click **Install**.

To install from the command line instead:

```bash
./odoo-bin -c odoo.conf -d your_database -i sale_urgent_order
```

## Configuration

### Warehouse recipient

The alert goes to the address set in the email template, defined in `sale_urgent_order/data/mail_template.xml`:

```xml
<field name="email_to">warehouse@example.com</field>
```

Change this to your real warehouse address before using the module in production, then upgrade the module (`-u sale_urgent_order`).

### Outgoing mail

The module queues the email, and Odoo delivers it through your outgoing mail server. Without one, messages stay in **Settings → Technical → Email → Emails** with an *Outgoing* or *Failed* status. Configure a server under **Settings → Technical → Outgoing Mail Servers**.

## Usage

1. Open a quotation or sales order.
2. Click **Mark Urgent**, or tick the **Urgent** checkbox and save.
3. The warehouse email is queued and the order turns red in the lists.
4. Use **Filters → Urgent** in any order list to see only flagged orders.
5. To clear the flag, a Sales Manager unticks **Urgent** and saves.

## Screenshots

| Order form | Order list | Urgent filter |
|---|---|---|
| ![Order form with Urgent checkbox and Mark Urgent button](docs/screenshots/form.png) | ![Quotation list with urgent rows in red](docs/screenshots/list.png) | ![Filters menu with the Urgent filter](docs/screenshots/filter.png) |

## Module structure

```
sale_urgent_order/
├── __manifest__.py              Module metadata and the list of data files
├── __init__.py
├── models/
│   ├── __init__.py
│   └── models.py                Urgent field, button action, save logic, email trigger
├── views/
│   └── sale_order_views.xml     Form field and button, list highlight, search filter
└── data/
    └── mail_template.xml        Warehouse notification email
```

## Technical notes

- **Extension, not modification.** The module extends `sale.order` through `_inherit` and inherits the existing form, list, and search views. No core Odoo file is edited, so the module survives Odoo updates.
- **Model-level logic.** `write()` and `create()` are overridden on `sale.order`. Before saving, `write()` records which orders are not yet urgent, so it can send the alert only for orders that are actually changing.
- **Manager check.** Removing the flag calls `env.user.has_group('sales_team.group_sale_manager')` and raises a `UserError` before the save runs, so a blocked change is never written.
- **Email through templates.** The alert uses a standard `mail.template` record, so the subject and body can be changed without touching Python.

## Known limitations

- The alert recipient is a single fixed address in the template, not a setting in the interface.
- There are no automated tests yet. The behavior has been verified manually.
- Translations are not included.

## Roadmap

- Make the warehouse recipient configurable in **Settings**.
- Add automated tests for the email trigger and the manager restriction.
- Send the alert to a mail group or follower list instead of a single address.

## License

Released under the [GNU LGPL v3](https://www.gnu.org/licenses/lgpl-3.0.html), the same license as Odoo Community.

## Author

Built by [adityajagtap976-collab](https://github.com/adityajagtap976-collab). Questions and suggestions are welcome through GitHub issues.