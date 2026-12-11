# Django assistant starter

Starter project for the tutorial "Add an AI Assistant to Django With Atlas Agent Engine."
It gives you a Django project set up for Django MongoDB Backend, the page styles, and six
help articles for Juniper & Pine, a fictional online home-goods store.

## Run it

You need Python 3.12 or later.

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
python -m pip install -r requirements.txt
```

```bash
python manage.py runserver --insecure
```

Open http://127.0.0.1:8000/. The `--insecure` flag serves the Django admin's styles while
debug is off. Use it only on your own computer.

The project layout comes from MongoDB's
[django-mongodb-project](https://github.com/mongodb-labs/django-mongodb-project) template.
