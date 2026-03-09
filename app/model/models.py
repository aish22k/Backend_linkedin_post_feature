
import uuid 
from sqlalchemy import (Integer, String, Column,Boolean,DateTime,Text,ForeignKey)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import  relationship
from sqlalchemy.sql import func
from app.database.base import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String, nullable=False)
    bio = Column(String)
    age = Column(Integer)
    gender = Column(String)
    hash_pass = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    is_deleted=Column(Boolean,default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    posts = relationship("Post", back_populates="user")
    # likes = relationship("Like", back_populates="user")
    # comments = relationship("Comment", back_populates="user")
    notifications = relationship("Notification", back_populates="user")
    following = relationship(
        "Follower",
        foreign_keys="Follower.follower_id",
        back_populates="follower"
    )
    followers = relationship(
        "Follower",
        foreign_keys="Follower.following_id",
        back_populates="following"
    )

class Post(Base):
    __tablename__ = "posts"

    post_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String)
    desc = Column(Text)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"))
    is_deleted=Column(Boolean,default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())

   
    user = relationship("User", back_populates="posts")
    #likes = relationship("Like", back_populates="post")
    #comments = relationship("Comment", back_populates="post")
    notifications = relationship("Notification", back_populates="post")



class Notification(Base):
    __tablename__ = "notifications"

    Noti_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"))
    post_id = Column(UUID(as_uuid=True), ForeignKey("posts.post_id"))
    message = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    user = relationship("User", back_populates="notifications")
    post = relationship("Post", back_populates="notifications")


class Follower(Base):
    __tablename__ = "followers"

    f_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    follower_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"))
    following_id = Column(UUID(as_uuid=True), ForeignKey("users.user_id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    follower = relationship(
        "User",
        foreign_keys=[follower_id],
        back_populates="following"
    )

    following = relationship(
        "User",
        foreign_keys=[following_id],
        back_populates="followers"
    )


# class Comment(Base):
#     __tablename__ = "comments"

#     Comment_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
#     user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
#     post_id = Column(UUID(as_uuid=True), ForeignKey("posts.id"))
#     content = Column(Text)
#     created_at = Column(DateTime(timezone=True), server_default=func.now())
#     user = relationship("User", back_populates="comments")
#     post = relationship("Post", back_populates="comments")



    # class Like(Base):
#     __tablename__ = "likes"

#     like_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
#     user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
#     post_id = Column(UUID(as_uuid=True), ForeignKey("posts.id"))
#     is_like = Column(Boolean, default=False)
#     created_at = Column(DateTime(timezone=True), server_default=func.now())
#     updated_at = Column(DateTime(timezone=True), server_default=func.now())
#     user = relationship("User", back_populates="likes")
#     post = relationship("Post", back_populates="likes")