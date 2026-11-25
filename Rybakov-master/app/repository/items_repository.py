from app.repository.base_repository import BaseRepository
from app.models import Item

class ItemsRepository(BaseRepository):
    def __init__(self):
        super().__init__(Item)
