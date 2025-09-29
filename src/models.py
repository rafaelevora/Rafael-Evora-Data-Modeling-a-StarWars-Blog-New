from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from sqlalchemy import Table, Column

# user_character = Table(
#     "user_character",
#     db.metadata,
#     Column("user_id", ForeignKey("user.id")),
#     Column("character_id", ForeignKey("character.id"))
# )


db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    favorite_characters: Mapped[List["Character"]] = relationship(secondary="user_character", back_populates="character_favorite_by_user")
    favorite_planets: Mapped[List["Planet"]] = relationship(secondary="user_planet", back_populates="planet_favorite_by_user")





    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
        }


class Character(db.Model):
    __tablename__ = "character"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    height: Mapped[int] = mapped_column(nullable=False)
    homeworld: Mapped["Planet"] = relationship(back_populates="characters_from_planet")
    homeworld_id: Mapped[int] = mapped_column(ForeignKey("planet.id"))
    character_favorite_by_user: Mapped[List["User"]] = relationship(secondary="user_character", back_populates="favorite_characters")
    



class Planet(db.Model):
    __tablename__ = "planet"
    id: Mapped[int] = mapped_column(primary_key=True)
    atmosphere: Mapped[str] = mapped_column(String(80), nullable=False)
    name: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    characters_from_planet: Mapped[List["Character"]] = relationship(back_populates="homeworld")
    planet_favorite_by_user: Mapped[List["User"]] = relationship(secondary="user_planet", back_populates="favorite_planets")



user_character = Table(
    "user_character",
    db.metadata,
    Column("user_id", ForeignKey("user.id")),
    Column("character_id", ForeignKey("character.id"))
)

user_planet = Table(
    "user_planet",
    db.metadata,
    Column("user_id", ForeignKey("user.id")),
    Column("planet_id", ForeignKey("planet.id"))
)


