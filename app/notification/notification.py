from sqlalchemy import event
from sqlalchemy.orm import Session,object_session
from app.database.session import SessionLocal

from app.model.models import Follower,Notification,Post,User

from logs.logs_uttils import get_logger
logger=get_logger("notification")
@event.listens_for(Post, "after_insert")
def create_notification(mapper, connection, target):

    db = Session(bind=connection)

    logger.info("Session is creating")
    user = db.query(User).filter(User.user_id == target.user_id).first()
   
    followers = db.query(Follower).filter(
        Follower.following_id == target.user_id
    ).all()
    logger.info("listing all follower")
    for follower in followers:
        notification = Notification(
            user_id=follower.follower_id,
            post_id=target.post_id,
            message=f"{user.name} posted a new update"
        )

        db.add(notification)
        logger.info("notification is sent")

    db.commit()
    db.refresh(notification)