# milkproject - Django (Milky frontend + AdminLTE admin)

This is a ready-to-run skeleton Django project containing:
- `frontend` app: Milky frontend templates (simple placeholders)
- `adminpanel` app: AdminLTE-like dashboard (skeleton placeholders)
- Example models: Customer, Product, MilkRecord
- Django admin registrations for models

## Quick start (SQLite)
1. Create a virtualenv and activate it:
   ```
   python -m venv venv
   source venv/bin/activate    # (or venv\Scripts\activate on Windows)
   pip install -r requirements.txt
   ```
2. Run migrations and create superuser:
   ```
   python manage.py migrate
   python manage.py createsuperuser
   ```
3. Run server:
   ```
   python manage.py runserver
   ```
4. Open:
   - Frontend: http://127.0.0.1:8000/
   - Admin-like dashboard: http://127.0.0.1:8000/dashboard/
   - Django admin: http://127.0.0.1:8000/admin/

## Using MySQL
Set an environment variable `MP_DB` with a database URL (recommended) or configure settings.py directly.
Example MP_DB value (replace credentials):
```
mysql://user:password@host:3306/dbname
```
If you use MySQL, install `mysqlclient` and ensure MySQL dev headers are present on your machine.

## Notes
- The AdminLTE and Milky templates included here are skeleton placeholders. Replace the files in:
  - `templates/adminpanel/` and `static/adminpanel/`
  - `templates/frontend/` and `static/frontend/`
  with the real AdminLTE and Milky assets you want to use.
- If you'd like, I can later integrate the full AdminLTE HTML/CSS/JS files into these folders once you provide them.
