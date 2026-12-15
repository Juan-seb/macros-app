import enum
from datetime import date

from sqlalchemy import Date, Enum, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class GoalType(str, enum.Enum):
    BULKING = "bulking"
    DEFINITION = "definition"
    RECOMPOSITION = "recomposition"

class WeightValueType(str, enum.Enum):
    POUNDS = 'lb'
    KILOGRAMS = 'kg'

class Goal(Base):
    __tablename__ = "goal"

    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("profile.id", ondelete="CASCADE"), index=True
    )
    calories_per_day: Mapped[float]
    protein_per_day: Mapped[float]
    carbs_per_day: Mapped[float]
    fats_per_day: Mapped[float]
    type: Mapped[GoalType] = mapped_column(
        Enum(
            GoalType,
            name="goal_type",
            values_callable=lambda members: [member.value for member in members],
        )
    )
    date_introduced: Mapped[date] = mapped_column(
        Date, server_default=func.current_date()
    )
    is_current_goal: Mapped[bool]

class Meal(Base):
    __tablename__ = "meal"

    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("profile.id", ondelete="CASCADE"), index=True
    )
    insert_at: Mapped[date] = mapped_column(
        Date, server_default=func.current_date()
    )
    description: Mapped[str] = mapped_column(String(255))
    calories: Mapped[float]
    protein: Mapped[float]
    carbs: Mapped[float]
    fats: Mapped[float]

class Weight(Base):
    __tablename__ = "weight"

    id: Mapped[int] = mapped_column(primary_key=True)
    profile_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("profile.id", ondelete="CASCADE"), index=True
    )
    value: Mapped[float]
    ValueType: Mapped[WeightValueType] = mapped_column(
        Enum(
            WeightValueType,
            name="weight_value_type",
            values_callable=lambda members: [member.value for member in members],
        )
    )
    insert_at: Mapped[date] = mapped_column(
        Date, server_default=func.current_date()
    )

class Profile(Base): 
    __tablename__ = "profile"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    height: Mapped[int]