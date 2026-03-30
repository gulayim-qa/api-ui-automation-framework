from config.config import Config
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from utils.patterns.metaclasses import SingletonMeta


class SQLConnect(metaclass=SingletonMeta):
    def __init__(self):
        self.user = Config.DB_USER
        self.password = Config.DB_PASSWORD
        self.host = Config.DB_HOST
        self.port = Config.DB_PORT
        self.config_str = f'{self.user}:{self.password}@{self.host}:{self.port}'

        self.sign_engine = create_engine(f"postgresql+psycopg2://{self.config_str}/dbo_signature")
        self.onboarding_engine = create_engine(f"postgresql+psycopg2://{self.config_str}/dbo_onboarding_fl")
        self.app_engine = create_engine(f"postgresql+psycopg2://{self.config_str}/dbo_application")

        self.sign_session = Session(bind=self.sign_engine)
        self.onboarding_session = Session(bind=self.onboarding_engine)
        self.app_session = Session(bind=self.app_engine)

        self.sessions = dict(sign_session=self.sign_session,
                             onboarding_session=self.onboarding_session,
                             app_session=self.app_session)

    def close_session(self):
        self.sign_session.close()
        self.app_session.close()
        self.onboarding_session.close()
