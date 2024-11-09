from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker

from services.database import USER, DATABASE, HOST, PASSWORD, PORT
from services.models import User

engine = create_engine(f"mysql+pymysql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}?charset=utf8mb4")
Session = sessionmaker(bind=engine)


def get_users():
    session = Session()

    try:
        users = session.query(User).all()
        return users if users else None

    except SQLAlchemyError as ex:
        session.rollback()
        print(f"Error lors de la collecte des users : {ex}")
    finally:
        session.close()


def create_user(session, data):
    try:
        phone_number = data.get('phone_number') + '@c.us'
        new_user = User(
            name=data.get('name'),
            phone_number=phone_number,
            pc_address_mac=data.get('pc_address_mac'),
            phone_address_mac=data.get('phone_address_mac'),
            activity=data.get('activity')
        )
        session.add(new_user)
        session.commit()
        return new_user
    except SQLAlchemyError as ex:
        session.rollback()
        print(f"Error lors de la création de l'utilisateur : {ex}")
        return None
    finally:
        session.close()

    # def pointe_user(user):
#     session = Session()
#     try:
#         user.pointed = True
#         session.add(user)
#         session.commit()
#         print("User pointed successfully.")
#     except SQLAlchemyError as ex:
#         session.rollback()
#         print(f"Erreur lors de la mise à jour: {ex}")
#     finally:
#         session.close()
