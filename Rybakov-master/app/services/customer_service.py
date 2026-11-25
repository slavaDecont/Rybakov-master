from typing import List, Optional
from app.services.base_service import BaseService
from app.repository import CountrepartiesRepository
from app.dto import CountrepartiesDTO

class CountrepartiesService(BaseService):
    def __init__(self):
        super().__init__(CountrepartiesRepository())

    def get_all_dto(self) -> List[CountrepartiesDTO]:
        countreparties = self.get_all()
        return [CountrepartiesDTO.from_model(c) for c in countreparties]

    def get_by_id_dto(self, countreparties_id: int) -> Optional[CountrepartiesDTO]:
        countreparties = self.get_by_id(countreparties_id)
        return CountrepartiesDTO.from_model(countreparties) if client else None

    def create_countrepartie(self, name: str, type: str, inn: str = None, address: str = None, phone: str = None):
        return self.repository.create(name=name, type=type, inn=inn, address=address, phone=phone)

    def update_countrepartie(self, countreparties_id: int, **kwargs):
        return self.repository.update(countreparties_id, **kwargs)