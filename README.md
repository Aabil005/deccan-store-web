# Deccan Store Web

A small e-commerce website built with **Django, HTML and CSS** — the web
version of the store I co-founded and ran through Instagram and WhatsApp.

## Features
- Product listing with search
- Product detail pages with live stock
- Session-based shopping cart
- Checkout that creates an order and reduces stock (database transaction,
  so stock can't go negative)
- Django admin for managing products and orders

## Run locally
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # to add products in /admin
python manage.py runserver
```
Then open http://127.0.0.1:8000/

## Tests
```bash
python manage.py test
```

## Skills shown
Django models/views/URLs/templates, HTML/CSS, forms and CSRF protection,
session cart, database transactions, admin customisation, unit tests.

## Who this is for
Small sellers and students who want a simple, readable Django e-commerce
starting point — product listing, cart, checkout and stock handling — that
they can run locally, learn from, and adapt for their own shop.

## Licence
MIT — see [LICENSE](LICENSE).
