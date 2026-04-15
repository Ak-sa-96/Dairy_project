# Run this script with: python populate_sample.py
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'milkproject.settings')
import django
django.setup()
from frontend.models import Customer
from adminpanel.models import Product, MilkRecord
from django.utils import timezone
c = Customer.objects.create(name='Test Customer', email='test@example.com', phone='9999999999')
p = Product.objects.create(name='Whole Milk', price=40.0)
MilkRecord.objects.create(customer=c, date=timezone.now().date(), liters=10.5, product=p)
print('Sample data created')
