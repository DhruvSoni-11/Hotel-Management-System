class Customer:
    def __init__(self,customer_id,name,phone,email):
        self.customer_id =customer_id
        self.name =name
        self.phone =phone
        self.email =email
        
        
    def display_detail(self):
        print(f"""
Customer ID: {self.customer_id}
Name: {self.name}
Phone: {self.phone}
Email: {self.email}""")
        
    def update_details(self,name,phone,email):
        self.name = name
        self.phone = phone
        self.email = email
        
        print("Customer Detail Updated!!!")
      
      
        
class CustomerManager:
    def __init__(self):
        self.customers = []
        self.next_customer_id = 1
    
    # new customer
    def register_customer(self,name,phone,email):
        name = name.strip()
        if name == "":
            return print("\nenter valid name")
        customer = Customer(self.next_customer_id,name,phone,email)
        
        self.customers.append(customer)
        
        self.next_customer_id +=1
        print("Customer Registerd Successfully!!!")
        print(f"Customer ID: {customer.customer_id}")
        
    def view_customers(self):
      
        if not self.customers:
            print("No customer registered yet.")
            return
        
        print("---------All Cutomers---------")
        for customer in self.customers:
            customer.display_detail()
            
    # search by customer_id
    def search_customer_by_id(self,customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                customer.display_detail()
                return customer
        print("Customer Not Found")
        return None
    
    # search by phone number
    def search_customer_by_phone(self,phone):
        for customer in self.customers:
            if customer.phone == phone:
                customer.display_detail()
                return customer
        print("Customer Not Found")
        return None
    
    def update_customer(self,customer_id,name,phone,email):
        customer = self.search_customer(customer_id)
        
        if customer is not None:
            customer.update_details(name,phone,email)
            
    # Delete
    def delete_customer(self,customer_id):
        customer = self.search_customer(customer_id)
        if customer is not None:
            self.customers.remove(customer)
            print("Customer deleted successfully")
            
            
    # count Customer
    def count_customers(self):
        print(f"Total customer: {len(self.customers)}")
        