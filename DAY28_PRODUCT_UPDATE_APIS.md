\# Day 28 – Product Update APIs



\## Topics Covered

\- PUT Requests

\- PATCH Requests

\- Partial Updates

\- Serializer Validation

\- Database Updates



\## Tasks Completed



1\. Create an endpoint to update product details.

2\. Support partial updates using PATCH.

3\. Validate updated values.

4\. Return a suitable response if the product does not exist.

5\. Test update operations using Postman.



\## API Implementation

\- Used Django REST Framework ModelViewSet.

\- Implemented PUT and PATCH update operations.

\- Used ProductSerializer for validation.

\- Used perform\_update() to save database changes.

\- Handled non-existing products with 404 Not Found.



\## Postman Testing

\- PUT – 200 OK

\- PATCH – 200 OK

\- Invalid Data – 400 Bad Request

\- Product Not Found – 404 Not Found



\*\*Status: All Tasks Completed\*\*

