from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Repository(Base):
    __tablename__ = 'repositories'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    stars = Column(Integer)
    forks = Column(Integer)
    commit_count = Column(Integer) 
    last_update = Column(DateTime)

    contributors = relationship("Contributor", back_populates="repository")

class Contributor(Base):
    __tablename__ = 'contributors'

    id = Column(Integer, primary_key=True)
    login = Column(String, nullable=False)
    contributions = Column(Integer)
    repo_id = Column(Integer, ForeignKey('repositories.id'))

    repository = relationship("Repository", back_populates="contributors")