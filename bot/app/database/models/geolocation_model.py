from sqlalchemy.orm import mapped_column, Mapped
from database.models.timestamp_model import Timestamp
from loader import Base



class Geolocation(Base,Timestamp):
    __tablename__ = 'geolocations'

    id : Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    telegram_id : Mapped[int] = mapped_column()
    is_sent : Mapped[bool] = mapped_column(default=False)
    longitude : Mapped[float] = mapped_column(nullable=True)
    latitude : Mapped[float] = mapped_column(nullable=True)