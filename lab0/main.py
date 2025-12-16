from sqlalchemy import create_engine, Integer, String, select
from sqlalchemy.orm import DeclarativeBase, Session, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(30), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)

    def __repr__(self) -> str:
        return f"User(id={self.id}, name='{self.name}', age={self.age})"


def print_rows(rows):
    for row in rows:
        print(row)


def main():
    DATABASE_URL = "postgresql+psycopg://user:password@localhost:5432/database"

    engine = create_engine(DATABASE_URL, echo=False)

    try:
        with engine.connect() as conn:
            print("Connection successful!")
    except Exception as e:
        print("Connection failed:", e)
        return

    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        users = [
            User(name="Alice", age=25),
            User(name="Bob", age=30),
            User(name="Charlie", age=35),
        ]
        session.add_all(users)
        session.commit()

        print("\nInitial data:")
        rows = session.scalars(select(User)).all()
        print_rows(rows)

        bob = session.scalars(select(User).where(User.name == "Bob")).first()
        if bob:
            bob.age = 31
            session.commit()

        print("\nAfter update:")
        rows = session.scalars(select(User)).all()
        print_rows(rows)

        print("\nWhere age > 30:")
        rows = session.scalars(select(User).where(User.age > 30)).all()
        print_rows(rows)

        charlie = session.scalars(select(User).where(User.name == "Charlie")).first()
        if charlie:
            session.delete(charlie)
            session.commit()

        print("\nAfter delete:")
        rows = session.scalars(select(User)).all()
        print_rows(rows)


if __name__ == "__main__":
    main()
