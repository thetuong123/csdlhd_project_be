from typing import List
from .schema import UpdateCustomerRequest
from typing import List
from fastapi import HTTPException
from .schema import UpdateCustomerRequest, UpdateAddressRequest
from cassandra.query import SimpleStatement
from src.cassandra import connect_to_cassandra
session = connect_to_cassandra()

def update_customer_info(request: UpdateCustomerRequest) -> UpdateCustomerRequest:
    query = "UPDATE customer SET "
    fields = []

    if request.full_name is not None:
        fields.append(f"full_name = '{request.full_name}'")

    if request.phone_number is not None:
        fields.append(f"phone_number = '{request.phone_number}'")

    if request.email is not None:
        fields.append(f"email = '{request.email}'")
    
    if request.gender is not None:
        fields.append(f"gender = '{request.gender}'")
    
    if request.dob is not None:
        fields.append(f"dob = '{request.dob}'")
    
    if request.career is not None:
        fields.append(f"career = '{request.career}'")

    query += ", ".join(fields) + f" WHERE id = {request.id};"
    # print(query)
    
    # Execute your database update statement here
    statement = SimpleStatement(query)
    rows = session.execute(statement)

    # Return the updated request object
    return request

def update_account_address (request: UpdateAddressRequest) -> UpdateAddressRequest:
    query = "UPDATE address SET "
    fields = []

    if request.name is not None and request.name is not "" :
        fields.append(f"address_name = '{request.name}'")

    if request.infor is not None and request.infor is not "":
        fields.append(f"address_info = '{request.infor}'")

    query += ", ".join(fields) + f" WHERE id = {request.id} AND customer_id = {request.customer_id};"
    print(query)
    
    # Execute your database update statement here
    statement = SimpleStatement(query)
    rows = session.execute(statement)

    # Return the updated request object
    return request
