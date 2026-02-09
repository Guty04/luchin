from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
    Base class for all models in the application.
    Inherits from SQLAlchemy's DeclarativeBase to provide a common base for all models.
    """
