from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

Base = declarative_base()

class UserSession(Base):
    __tablename__ = 'user_sessions'

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    session_token = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime)

class SessionStore:
    def __init__(self, database_url):
        self.engine = create_engine(database_url)
        Base.metadata.create_all(bind=self.engine)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)

    def create_session(self, user_id, session_token, expires_at):
        db = self.SessionLocal()
        try:
            session = UserSession(user_id=user_id, session_token=session_token, expires_at=expires_at)
            db.add(session)
            db.commit()
            db.refresh(session)
            return session
        finally:
            db.close()

    def get_session(self, session_token):
        db = self.SessionLocal()
        try:
            return db.query(UserSession).filter(UserSession.session_token == session_token).first()
        finally:
            db.close()

    def delete_session(self, session_token):
        db = self.SessionLocal()
        try:
            session = db.query(UserSession).filter(UserSession.session_token == session_token).first()
            if session:
                db.delete(session)
                db.commit()
        finally:
            db.close()