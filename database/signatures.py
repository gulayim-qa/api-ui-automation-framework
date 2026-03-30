from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import DeclarativeBase, Session
from sqlalchemy import desc
from typing import Optional


class Base(DeclarativeBase):
    pass


class OtpCode(Base):
    __tablename__ = "otp_codes"

    id = Column(String, primary_key=True)
    reference_id = Column(String)
    code = Column(String)
    phone = Column(String)
    template = Column(String)
    language = Column(String)
    ttl = Column(Integer)
    expires_at = Column(DateTime)
    created_at = Column(DateTime)


class OtpTools:
    def __init__(self, session: dict):
        self.session: Session = session["otp_session"]

    def get_code(self, phone: str) -> Optional[str]:

        record = (
            self.session.query(OtpCode)
            .filter(OtpCode.phone == phone)
            .order_by(desc(OtpCode.expires_at))
            .first()
        )
        return record.code if record else None
