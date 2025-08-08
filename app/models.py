from sqlalchemy import Boolean, Column, Integer, String, DateTime, func, Table, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


class User(Base):
    __tablename__="users"

    id=Column(Integer, primary_key=True, index=True)
    full_name=Column(String, index=True)
    email= Column(String, unique=True, index=True, nullable=False)
    hashed_password=Column(String, nullable=False)
    is_active=Column(Boolean,default=True)
    is_superuser=Column(Boolean, default=False)

    training_plans = relationship("Training_Plans", back_populates="owner")
    training_units = relationship("Training_Units", back_populates="owner")
    exercises = relationship("Exercises", back_populates="owner")


class Exercises(Base):
    __tablename__="exercises"

    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, index=True)
    description=Column(String, index=True)
    target_body_part_id=Column(Integer, ForeignKey("body_parts.id"))
    exercise_type_id=Column(Integer,ForeignKey("exercise_types.id"))
    level_id=Column(Integer, ForeignKey("levels.id"))
    owner_id=Column(Integer, ForeignKey("users.id"), nullable=True)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

    owner = relationship("User", back_populates="exercises")
    target_body_part = relationship("Body_Parts")
    exercise_type = relationship("Exercise_Types")
    level = relationship("Levels")


class Body_Parts(Base):
    __tablename__="body_parts"
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, index=True, unique=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())


class Exercise_Types(Base):
    __tablename__="exercise_types"
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, index=True, unique=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())


class Levels(Base):
    __tablename__="levels"
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, index=True, unique=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())


class Training_Plans(Base):
    __tablename__="training_plans"
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, index=True)
    description=Column(String, index=True)
    owner_id=Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())
    
    owner = relationship("User", back_populates="training_plans")
    training_units = relationship("Training_Units", secondary="training_plan_training_unit", back_populates="training_plans")


class Training_Units(Base):
    __tablename__="training_units"

    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, index=True)
    description=Column(String, index=True)
    owner_id=Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

    owner = relationship("User", back_populates="training_units")
    exercises = relationship("Exercises", secondary="training_unit_exercise")
    training_plans = relationship("Training_Plans", secondary="training_plan_training_unit", back_populates="training_units")


training_plan_training_unit= Table("training_plan_training_unit", Base.metadata,
                                    Column("training_plan_id", Integer, ForeignKey("training_plans.id"), primary_key=True),
                                    Column("training_unit_id", Integer, ForeignKey("training_units.id"), primary_key=True))

training_unit_exercise=Table("training_unit_exercise", Base.metadata,
                                    Column("training_unit_id", Integer, ForeignKey("training_units.id"), primary_key=True),
                                    Column("exercise_id", Integer, ForeignKey("exercises.id"), primary_key=True))
