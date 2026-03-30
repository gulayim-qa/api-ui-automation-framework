from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, UUID
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class Consents(Base):
    __tablename__ = 'consents'
    id = Column(UUID(), primary_key=True)
    prospect_id = Column(String())
    sign_id = Column(UUID())
    offer_code = Column(String())
    offer_version_code = Column(String())
    accepted_at = Column(DateTime(), default=datetime.now(timezone.utc))
    created_at = Column(DateTime(), default=datetime.now(timezone.utc))


class ConsentsTools:

    def __init__(self, session):
        self.session = session['onboarding_session']

    def get_offer(self, user):

        return self.session.query(Consents).filter(
            Consents.prospect_id == user.prospect_id, Consents.offer_code == '00001'
        ).first()

    def delete_offer(self, user):
        offer = self.session.query(Consents).filter(
            Consents.prospect_id == user.prospect_id, Consents.offer_code == '00001'
        ).first()
        if offer is None:
            return
        else:
            self.session.delete(offer)
            self.session.commit()
