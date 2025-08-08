from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
  email:EmailStr
  full_name: Optional[str]= None

class CreateUser(UserBase):
  password: str

class User(UserBase):
  id: int
  is_active: bool
  is_superuser: bool

  class Config:
    from_attributes: True

class ExerciseTypeBase(BaseModel):
  name: str

class CreateExerciseType(ExerciseTypeBase):
 pass

class ExerciseType(ExerciseTypeBase):
  id: int
  class Config:
    from_attributes= True

class BodyPartsBase(BaseModel):
  name: str

class CreateBodyParts(BodyPartsBase):
  pass 

class BodyParts(BodyPartsBase):
  id: int
  class Config:
    from_attributes=True

class LevelsBase(BaseModel):
  name: str

class CreateLevels(LevelsBase):
  pass 

class Levels(LevelsBase):
  id: int

  class Config:
    from_attributes=True

class ExercisesBase(BaseModel):
    name: str
    description: Optional[str] = None
    target_body_part_id: int
    exercise_type_id: int
    level_id: int

class CreateExercises(ExercisesBase):
  pass 

class Exercises(ExercisesBase):
  id: int
  owner_id: Optional[int]= None
  
  target_body_part: BodyParts
  exercise_type: ExerciseType
  level: Levels

  class Config:
    from_attributes=True

#Training Units
# 
class TrainingUnitsBase(BaseModel):
  name: str
  description: Optional[str]= None

class CreateTrainingUnits(TrainingUnitsBase):
  exercise_ids: List[int]=[]

class TrainingUnits(TrainingUnitsBase):
  id: int
  owner_id: int
  exercises: List[Exercises]=[]

  class Config:
    from_attributes=True

class TrainingPlansBase(BaseModel):
  name: str
  description: Optional[str]= None

class CreateTrainingPlan(TrainingPlansBase):
  training_units_ids: List[int]=[]

class TrainingPlans(TrainingPlansBase):
  id: int
  owner_id: int
  training_units: List[TrainingUnits]= []

  class Config:
    from_attributes=True