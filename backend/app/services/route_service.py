import uuid
from requests import Session
from fastapi import HTTPException
from app.schemas.route_schema import RouteBody, RouteUpdateIn
from app.crud.office_crud import get_office
from app.crud.route_office_crud import add_route_office, delete_route_office, update_route_office
from app.crud.routes_crud import add_route, delete_route, get_route


def add_new_route_office(db: Session, route_details: RouteBody, route_id: uuid.UUID):
    stops = [] # We will store the actual Model objects here
    try:
        for route_office in route_details.via:
            office_exists = get_office(db, route_office.office_id)
            
            if not office_exists:
                raise HTTPException(
                    status_code=404, 
                    detail=f"Office with id {route_office.office_id} not found"
                )

            # add_route_office returns a Model instance
            stop_obj = add_route_office(
                db, 
                route_id=route_id, 
                office_id=route_office.office_id,
                office_sequence=route_office.sequence,
                distance_km=route_office.distance_km
            )
            stops.append(stop_obj) # Store the OBJECT, not a dict

        db.commit()
        
        # Now refresh works because these are Model instances
        for stop in stops:
            db.refresh(stop)

    except Exception as e:
        db.rollback()
        raise e

    # Construct the response dictionary at the very end
    return {
        "route_id": route_id,
        "name": route_details.name,
        "via": [
            {
                "route_id": s.route_id,
                "office_id": s.office_id,
                "office_sequence": s.office_sequence,
                "distance_km": s.distance_km
            } for s in stops
        ]
    }

def add_new_route(db: Session, route_details: RouteBody):
    route = add_route(db, route_details.name)
    
    return add_new_route_office(db, route_details, route.route_id)
    


def edit_route(db: Session, new_data: RouteUpdateIn):
    route = get_route(db, new_data.route_id)
    if not route:
        raise HTTPException(status_code=404, detail="Route not found")
    
    sequence = []
    for route_office in new_data.via:
        if new_data.via.route_id != route.route_id:
            raise HTTPException(status_code=400, detail="Route ID in the body does not match the route being updated")
        
        office_exists = get_office(db, route_office.office_id)
        
        if not office_exists:
            raise HTTPException(
                status_code=404, 
                detail=f"Office with id {route_office.office_id} not found"
            )
            
        sequence.append(route_office.via.sequence)
    
    if len(set(sequence)) != len(sequence):
        raise HTTPException(status_code=400, detail="Duplicate office_sequence values found in the list")
    
    delete_route_office(db, route.route_id)
    
    return add_new_route_office(db, new_data, route.route_id)


def delete_old_route(db: Session, route_id: uuid.UUID):
    if not get_route(db, route_id):
        raise HTTPException(status_code=404, detail="Route not found")
    
    
    try:
        delete_route_office(db, route_id)
        delete_route(db, route_id)
        
        return "Route deleted successfully"
    except HTTPException as e:
        raise HTTPException(status_code=e.status_code, detail=e.detail)