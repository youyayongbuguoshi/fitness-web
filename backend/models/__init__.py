from models.ai_message import AIMessage
from models.checkin import Checkin
from models.user import User
from models.workout_plan import WorkoutPlan


def import_all_models() -> None:
    """Import all ORM models so Alembic can discover their tables."""
    _ = (User, WorkoutPlan, Checkin, AIMessage)


__all__ = ["AIMessage", "Checkin", "User", "WorkoutPlan", "import_all_models"]
