from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.updateaccount.service import CustomerService
from src.postgres import get_db 
from src.models import Customer, Address
from .schema import UpdateCustomerRequest,UpdateAddressRequest


router = APIRouter()

@router.get("/addresses")
async def get_all_addresses(db: Session = Depends(get_db)):
    customer_service = CustomerService(db)
    try:
        addresses = customer_service.get_all_addresses(db)  # Truyền db vào đây
        return addresses
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
#get customer by id
@router.get("/{customer_id}")
async def get_customer(customer_id: int, db: Session = Depends(get_db)):
    customer_service = CustomerService(db)
    try:
        customer = customer_service.get_customer_by_id(customer_id)
        if customer is None:
            raise HTTPException(status_code=404, detail="Customer not found")
        return customer
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
#get 1 customer addresses    
@router.get("/{customer_id}/addresses")
async def get_customer_addresses(customer_id: int, db: Session = Depends(get_db)):
    customer_service = CustomerService(db)
    try:
        addresses = customer_service.get_customer_addresses(customer_id)
        return addresses
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

#update customer
@router.put("/{customer_id}")
async def update_customer(inputdata: UpdateCustomerRequest, db: Session = Depends(get_db)):
    customer_service = CustomerService(db)
    try:
        customer = customer_service.update_customer(inputdata)
        return customer
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
# update 1 customer address
@router.put("/{customer_id}/addresses/{address_id}")
async def update_customer_address(inputdata: UpdateAddressRequest, db: Session = Depends(get_db)):
    customer_service = CustomerService(db)
    try:
        address = customer_service.update_customer_address(inputdata)
        return address
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

        
#add new address for 1 customer
@router.post("/{customer_id}/addresses")
async def add_new_address(customer_id: int, inputdata: UpdateAddressRequest, db: Session = Depends(get_db)):
    customer_service = CustomerService(db)
    try:
        address = customer_service.add_new_address(customer_id, inputdata)
        return address
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


#delete 1 customer address
@router.delete("/{customer_id}/addresses/{address_id}")
async def delete_customer_address(customer_id: int, address_id: int, db: Session = Depends(get_db)):
  customer_service = CustomerService(db)
  try:
    address = customer_service.delete_customer_address(customer_id, address_id)
    return address
  except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))

            
