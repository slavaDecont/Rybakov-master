from flask import request, Blueprint
from app.views import BaseAPIView
from app.services.customer_service import CustomersService

customer_bp = Blueprint("customer", __name__)

class CustomerListAPI(BaseAPIView):
    def __init__(self):
        self.service = CustomersService()

    def get(self):
        customer = self.service.get_all_dto()
        return self._success_response({"customer": [c.to_dict() for c in customer]})

    def post(self):
        data = request.get_json()
        if not data or "name" not in data or "type" not in data:
            return self._error_response("Укажите name и type")

        try:
            customer = self.service.create_customer(
                name=data["name"], type=data["type"],
                inn=data.get("inn"), address=data.get("address"), phone=data.get("phone")
            )
            return self._success_response({"message": "Контрагент создан", "client_id": customer.id}, 201)
        except ValueError as e:
            return self._error_response(str(e))

class CustomerDetailAPI(BaseAPIView):
    def __init__(self):
        self.service = CustomerService()

    def get(self, customer_id):
        customer = self.service.get_by_id_dto(customer_id)
        if not customer:
            return self._not_found_response("Контрагент")
        return self._success_response(customer.to_dict())

    def put(self, client_id):
        data = request.get_json()
        if not data:
            return self._error_response("Нет данных")

        try:
            customer = self.service.update_customer(
                client_id, name=data.get("name"), inn=data.get("inn"),
                address=data.get("address"), phone=data.get("phone"), type=data.get("type")
            )
            if not customer:
                return self._not_found_response("Контрагент")
            return self._success_response({"message": "Контрагент обновлён"})
        except ValueError as e:
            return self._error_response(str(e))

    def delete(self, client_id):
        customer = self.service.get_by_id(client_id)
        if not customer:
            return self._not_found_response("Контрагент")
        self.service.delete(client_id)
        return self._success_response({"message": "Контрагент удалён"})

customer_bp.add_url_rule("/", view_func=CustomerListAPI.as_view("customer_list"))
customer_bp.add_url_rule("/<int:client_id>", view_func=CustomerDetailAPI.as_view("customer_detail"))