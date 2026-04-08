from datetime import datetime
import uuid
from sqlalchemy import Select, and_, delete, update
from app.models import Token
from requests import Session

def delete_all_tokens(db: Session, user_id: uuid.UUID):
    stmt = delete(Token).where(Token.user_id == user_id)
    db.execute(stmt)
    db.commit()
    
def add_tokens(db: Session, user_id: uuid.UUID, client_id: uuid.UUID, access_token: str, refresh_token: str, expires: datetime):
    tokens = Token(user_id=user_id, client_id=client_id, access_token=access_token, refresh_token=refresh_token, expires_at=expires)
    db.add(tokens)
    db.commit()
    db.refresh(tokens)
    
    return tokens

def get_tokens(db: Session, refresh_token: str) -> Token:
    """return the tokens associated to the refresh token

    Args:
        db (Session): database instance
        refresh_token (str): current refresh token passed

    Returns:
        Token: access token, refresh token, tokens type
    """
    stmt = Select(Token).where(Token.refresh_token == refresh_token)
    return db.execute(stmt).scalars().first()

def update_revoked(db: Session, token: Token):
    """update the status of the token

    Args:
        db (Session): database instance
        token (Token): token instance
    """
    token.revoked = True
    db.commit()

def update_user_token_data(db: Session, user_id: uuid.UUID, client_id: uuid.UUID):
    """update the status of the token, based on user_id and client_id

    Args:
        db (Session): database instance
        user_id (uuid.UUID): unique id of the user
        client_id (uuid.UUID): unique id of the client
    """
    stmt = update(Token).where(and_(Token.user_id == user_id, Token.client_id == client_id)).values(revoked = True)
    db.execute(stmt)
    db.commit()