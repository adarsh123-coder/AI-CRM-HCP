from sqlalchemy import func

from app.database.session import SessionLocal
from app.models.hcp import HCP
from app.models.interaction import Interaction


def get_dashboard_data():
    db = SessionLocal()

    try:
        total_doctors = db.query(HCP).count()

        total_interactions = db.query(Interaction).count()

        positive = (
            db.query(Interaction)
            .filter(Interaction.sentiment == "Positive")
            .count()
        )

        neutral = (
            db.query(Interaction)
            .filter(Interaction.sentiment == "Neutral")
            .count()
        )

        negative = (
            db.query(Interaction)
            .filter(Interaction.sentiment == "Negative")
            .count()
        )

        followups = (
            db.query(Interaction)
            .filter(Interaction.follow_up.isnot(None))
            .count()
        )

        recent = (
            db.query(Interaction)
            .order_by(Interaction.created_at.desc())
            .limit(5)
            .all()
        )

        recent_data = []

        for item in recent:

            doctor = (
                db.query(HCP)
                .filter(HCP.id == item.hcp_id)
                .first()
            )

            recent_data.append(
                {
                    "doctor": doctor.doctor_name if doctor else "",
                    "meeting_date": str(item.meeting_date),
                    "meeting_type": item.meeting_type,
                    "topics": item.topics,
                    "sentiment": item.sentiment,
                }
            )

        product_stats = (
            db.query(
                Interaction.topics,
                func.count(Interaction.id)
            )
            .group_by(Interaction.topics)
            .all()
        )

        top_products = [
            {
                "product": p,
                "count": c
            }
            for p, c in product_stats
            if p
        ]

        return {
            "total_doctors": total_doctors,
            "total_interactions": total_interactions,
            "positive": positive,
            "neutral": neutral,
            "negative": negative,
            "followups": followups,
            "top_products": top_products,
            "recent_interactions": recent_data,
        }

    finally:
        db.close()