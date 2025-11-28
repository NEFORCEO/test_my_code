from db.base import Model
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer

import config

class Register(Model):
    __tablename__ = config.MODEL_1
    username: Mapped[str] = mapped_column(String, primary_key=True)
    token: Mapped[str] = mapped_column(String, index=True)
    balance: Mapped[int] = mapped_column(Integer, index=True, default=0)
    
    