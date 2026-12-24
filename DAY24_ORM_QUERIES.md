\# Day 24 - Django ORM and Querying



\## Topics Covered

\- Django ORM

\- QuerySets

\- filter(), get(), exclude()

\- Model Managers

\- Related Object Queries



\## Tasks Completed



\### 1. Database Queries

\- Product.objects.all()

\- Category.objects.all()

\- Supplier.objects.all()



\### 2. Find Products by SKU and Name

\- Product.objects.filter(name="Laptop")

\- Product.objects.filter(name\_\_icontains="lap")

\- Product.objects.filter(sku\_\_icontains="TEST")

\- Product.objects.get(sku="DAY24-TEST-001")



\### 3. Retrieve Products by Category or Supplier

\- Product.objects.filter(category\_\_name="Electronics")

\- Product.objects.filter(supplier\_\_name="ABC Suppliers")



\### 4. Other ORM Queries

\- Product.objects.exclude(name="Laptop")

\- Product.objects.count()

\- Category.objects.count()

\- Supplier.objects.count()



\### 5. Testing

All ORM queries were tested successfully using Django Shell.



\## Expected Output

ORM queries prepared and tested for Products, Categories, and Suppliers.



\## Status

Day 24 Completed Successfully.

