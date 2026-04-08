from requests import Session
from sqlalchemy import Select, update
from app.models import Client
import uuid

def get_client_by_id(db: Session, client_id: uuid.UUID) -> Client:
    """Return client details based on the client_id

    Args:
        db (Session): database instance
        client_id (uuid.UUID): unique id of client

    Returns:
        Client: details of the client
    """
    stmt = Select(Client).where(Client.clients_id==client_id)
    return db.execute(stmt).scalars().first()

def update_client_status(db: Session, client_id: uuid.UUID, status: bool):
    """Update the status of the client.
       either true or false

    Args:
        db (Session): database instance
        client_id (uuid.UUID): unique if of client
        status (bool): active or non-active status of client
    """
    stmt = update(Client).where(Client.clients_id==client_id).values(is_active=status)
    db.execute(stmt)
    db.commit()
    
def add_client(db: Session, client_name: str, hash_secret: str, redirect_url: str) -> Client:
    """add a new client to the database

    Args:
        db (Session): database instance
        client_name (str): name of the client
        hash_secret (str): hashed secret of client
        redirect_url (str): redirection url of client

    Returns:
        Client: details of client
    """
    client = Client(client_name=client_name, client_secret= hash_secret, redirect_url=redirect_url)
    db.add(client)
    db.commit()
    db.refresh(client)
    
    return client