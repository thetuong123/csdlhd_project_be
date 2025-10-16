from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.models import Customer, Address

class CustomerService:
    def get_all_addresses(self, db: Session):
        return db.query(Address).all()

    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_customer_by_id(self, customer_id: int):
        customer = self.db_session.query(Customer).filter(Customer.id == customer_id).first()
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")
        return customer

    def get_customer_addresses(self, customer_id: int):
        # Kiểm tra xem customer_id có tồn tại không
        # customer = self.db_session.query(Customer).filter(Customer.id == customer_id).first()
        # if not customer:
        #     raise HTTPException(status_code=404, detail="Customer not found")

        # Thực hiện truy vấn dữ liệu về địa chỉ của khách hàng
        addresses = self.db_session.query(Address).filter(Address.customer_id == customer_id).all()
        return addresses
    

    def update_customer(self, inputdata):
        customer = self.db_session.query(Customer).filter(Customer.id == inputdata.id).first()
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")
        customer.full_name = inputdata.full_name
        customer.email = inputdata.email
        customer.phone_number = inputdata.phone_number
        customer.gender= inputdata.gender
        customer.dob = inputdata.dob
        customer.career = inputdata.career
        self.db_session.commit()
        return customer
    
    def update_customer_address(self, inputdata):
        address = self.db_session.query(Address).filter(Address.id == inputdata.id).first()
        if not address:
            raise HTTPException(status_code=404, detail="Address not found")
        address.name = inputdata.name
        address.infor = inputdata.infor
        self.db_session.commit()
        return address
    
    def delete_customer_address(self, customer_id, address_id):
        print(customer_id, address_id)

        address = self.db_session.query(Address).filter(Address.id == address_id and Address.customer_id==customer_id).first()
        if not address:
            raise HTTPException(status_code=404, detail="Address not found")
        self.db_session.delete(address)
        self.db_session.commit()
        return address
    
    def add_new_address(self, customer_id, inputdata):
        address = Address(customer_id=customer_id, name=inputdata.name, infor=inputdata.infor)
        self.db_session.add(address)
        self.db_session.commit()
        return address
        
