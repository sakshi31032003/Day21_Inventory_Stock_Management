
from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):

    response = exception_handler(exc, context)

    if response is not None:

        if response.status_code == 404:
            message = "Product not found!"

        elif response.status_code == 400:
            message = "Validation failed!"

        else:
            message = "Request failed!"

        response.data = {
            "success": False,
            "message": message,
            "errors": response.data
        }

    return response
