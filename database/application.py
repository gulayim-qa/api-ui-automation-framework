from typing import Optional

from sqlalchemy import Column, Integer, String, DateTime, JSON, UUID
from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    pass


class EntityRecord(Base):
    __tablename__ = "entity_records"

    id = Column(UUID, primary_key=True)
    status = Column(Integer)
    client_id = Column(String)
    entity_type = Column(String)
    parameters = Column(JSON)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    expires_at = Column(DateTime)
    retry_count = Column(Integer)
    client_type = Column(String)
    external_client_id = Column(String)
    profile_id = Column(String)
    external_profile_id = Column(String)
    reference_id = Column(String)


class EntityTools:
    def __init__(self, session: dict):
        self.session: Session = session["entity_session"]

    def find_entities(self, user, entity_type: str = "default"):
        if entity_type == "default":
            return self.session.query(EntityRecord).filter(
                EntityRecord.status < 50,
                EntityRecord.status >= -1,
                EntityRecord.entity_type == entity_type,
                EntityRecord.external_client_id == user.client_id,
            )
        return self.session.query(EntityRecord).filter(
            EntityRecord.status < 50,
            EntityRecord.status >= -1,
            EntityRecord.entity_type == entity_type,
            EntityRecord.external_client_id == user.profile_id,
        )

    def update_reference_id(self, user) -> None:
        item = self.find_entities(user).first()
        if item is None:
            return

        item.parameters["reference_id"] = "test_reference"

        self.session.query(EntityRecord).filter(
            EntityRecord.status < 50,
            EntityRecord.status > -2,
            EntityRecord.entity_type == "secondary",
            EntityRecord.external_client_id == user.client_id,
        ).update({"parameters": item.parameters})

        self.session.commit()

    def delete_entity(self, user) -> None:
        items = self.find_entities(user).all()
        if not items:
            return

        for item in items:
            self.session.delete(item)

        self.session.commit()

    def delete_entity_by_id(self, entity_id) -> None:
        item: Optional[EntityRecord] = (
            self.session.query(EntityRecord)
            .filter(EntityRecord.id == entity_id)
            .first()
        )
        if not item:
            return

        self.session.delete(item)
        self.session.commit()
