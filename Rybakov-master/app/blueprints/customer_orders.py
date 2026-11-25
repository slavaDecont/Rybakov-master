from flask import Blueprint, jsonify
from app.extensions import db

customer_orders = Blueprint('customer_orders', __name__)


@customer_orders.route("/", methods=['GET'])
def list_counterparts_orders():
    orders = db.session.execute(db.select(CustomerOrders)).scalars().all()
    return jsonify({
        'customer_orders': [{
            'id': str(o.customer_order_id),
            "order_number": o.order_number,
            "order_date": o.order_date.isoformat() if o.order_date else None,
            "customer_id": str(o.customer_id),
            "executor_id": str(o.executor_id),
            "total_amount": str(o.total_amount) if o.total_amount else None,
            "created_at": str(o.created_at) if o.created_at else None,

        }
        for o in orders
        ]
    }), 200

