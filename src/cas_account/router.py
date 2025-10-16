from fastapi import APIRouter, HTTPException
from typing import List
from .schema import UpdateCustomerRequest,UpdateAddressRequest
from .service import update_customer_info, update_account_address
router = APIRouter()

@router.put("/info/")
async def update_customer(request: UpdateCustomerRequest):
    try:
        return update_customer_info(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/address/")
async def update_address(request: UpdateAddressRequest):
    try:
        return update_account_address(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))