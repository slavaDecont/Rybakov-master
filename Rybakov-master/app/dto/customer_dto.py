from dataclasses import dataclass, asdict
from typing import Optional

@dataclass
class CustomerDTO:
    customer_id: int
    name: str
    inn: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    type: str = ""
    created_at: Optional[str] = None

    @classmethod
    def from_model(cls, customer) -> "CustomerDTO":
        return cls(
            customer_id=customer.id,
            name=customer.name,
            inn=customer.inn,
            address=customer.address,
            phone=customer.phone,
            type=customer.type,
            created_at=customer.created_at.isoformat() if customer.created_at else None,
        )

    def to_dict(self) -> dict:
        return asdict(self)