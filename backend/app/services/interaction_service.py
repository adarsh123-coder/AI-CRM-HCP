from sqlalchemy.orm import Session

from app.models.interaction import Interaction
from app.schemas.interaction import InteractionCreate


def create_interaction(db: Session, interaction: InteractionCreate):
    """
    Create a new interaction.
    """

    db_interaction = Interaction(
        **interaction.model_dump()
    )

    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)

    return db_interaction


def get_all_interactions(db: Session):
    """
    Return all interactions.
    """

    return db.query(Interaction).all()


def get_interaction_by_id(db: Session, interaction_id: int):
    """
    Return a single interaction by ID.
    """

    return (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )


def delete_interaction(db: Session, interaction_id: int):
    """
    Delete an interaction by ID.
    """

    interaction = (
        db.query(Interaction)
        .filter(Interaction.id == interaction_id)
        .first()
    )

    if interaction:
        db.delete(interaction)
        db.commit()

    return interaction