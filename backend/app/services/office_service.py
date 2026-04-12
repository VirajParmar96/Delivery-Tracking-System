import datetime
from http.client import HTTPException
import uuid
from requests import Session

from app.schemas.office_schema import OfficeBody, OfficeUpdateIn
from app.crud.office_crud import add_office, get_all_office, get_office, update_office, delete_office
from app.utils.helpers import response


def add_office_details(db: Session, office_details: OfficeBody, user_id: uuid.UUID):
    
    office = add_office(db, office_details.latitude, office_details.longitude, office_details.address, office_details.city, office_details.state, office_details.postal_code, user_id)
    
    return office

def get_all_office_details(db: Session):
    offices = get_all_office(db)
    
    details = []
    for office in offices:
        details.append({
            "office_id": office.office_id,
            "latitude": office.latitude,
            "longitude": office.longitude,
            "address": office.address,
            "city": office.city,
            "state": office.state,
            "postal_code": office.postal_code,
            "created_at": office.created_at,
            "updated_at": office.updated_at,
            "updated_by": office.updated_by,
        })
        
    return details


def get_office_details(db: Session, office_id: uuid.UUID):
    office = get_office(db, office_id)
    
    if not office:
        raise HTTPException(status_code=404, detail="Invalid office_id")
    
    return office


def update_office_details(db: Session, new_details: OfficeUpdateIn, user_id: uuid.UUID):
    
    
    office = get_office(db, new_details.office_id)
    
    if not office:
        raise HTTPException(status_code=404, detail="Invalid office_id")
    
    updated_at = datetime.datetime.now()
    
    new_details = update_office(db, new_details.office_id, new_details.latitude, new_details.longitude, new_details.address, new_details.city, new_details.state, new_details.postal_code, updated_at, user_id)
    
    return new_details


def remove_office(db: Session, office_id: uuid.UUID):
    office = get_office(db, office_id)
    
    if not office:
        raise HTTPException(status_code=404, detail="Invalid office_id")
    
    
    try:
        delete_office(db, office_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")
    
    return response(200, None, "Office removed successfully")