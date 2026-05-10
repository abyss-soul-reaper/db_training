import re
from   helper          import *
from   operations_enum import *

NAME_PATTERN = re.compile(r"[A-Za-z]+(?:\s[A-Za-z]+)*")
BIRTH_PATTERN = re.compile(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$")
SEX_PATTERN = re.compile(r"^[FM]$")

class InterFace:
    def __init__(self):
        self.operation_enum = OperationsEnum

    # =====     INCLUDE DATA HANDLERS      =====
    @staticmethod
    def include_emp_data():
        emp_id = input("Enter employee ID: ").strip()
        while not emp_id.isdigit():
            emp_id = input("Enter employee ID Correctly e.g.(101): ").strip()

        first_name = input("Enter first name: ").strip().title()
        while not re.fullmatch(NAME_PATTERN, first_name):
            first_name = input('Enter first name (Alphabetical name): ').strip().title()

        last_name = input("Enter last name: ").strip().title()
        while not re.fullmatch(NAME_PATTERN, last_name):
            last_name = input('Enter last name (Alphabetical name): ').strip().title()

        birth_date = input("Enter birth date (YYYY-MM-DD): ").strip()
        while not re.fullmatch(BIRTH_PATTERN, birth_date):
            birth_date = input("Enter birth date e.g.(1973-01-22): ").strip()

        sex = input("Enter sex (M|F): ").strip().upper()
        while not re.fullmatch(SEX_PATTERN, sex):
            sex = input("Enter sex (Masculine|Feminine): ").strip().upper()

        salary = input("Enter salary: ").strip()
        while not salary.isdigit():
            salary = input("Enter salary Correctly e.g.(Inter 10000): ").strip()

        super_id = input("Enter supervisor ID (or leave blank if none): ").strip()

        emp_data = {
            "emp_id":         emp_id,
            "first_name": first_name,
            "last_name":   last_name,
            "birth_date": birth_date,
            "sex":               sex,
            "salary":         salary,
            "super_id":     super_id if super_id else None,
        }

        return emp_data

    @staticmethod
    def include_branch_data():
        branch_id = input("Enter branch ID: ").strip()
        while not branch_id.isdigit():
            branch_id = input("Enter branch ID correctly e.g.(1,2,3,4...): ").strip()

        branch_name = input("Enter branch name: ").strip().title()
        while not re.fullmatch(NAME_PATTERN, branch_name):
            branch_name = input("Enter branch name correctly e.g.(corporate...): ").strip().title()

        mgr_id = input("Enter manager ID: ").strip()
        while not mgr_id.isdigit():
            mgr_id = input("Enter manager ID correctly e.g.(100): ").strip()

        mgr_start_date = input("Enter manager start date: ").strip()
        while not re.fullmatch(BIRTH_PATTERN, mgr_start_date):
            mgr_start_date = input("Enter manager start date correctly e.g.(1967-11-17): ").strip()

        branch_data = {
            "branch_id":           branch_id,
            "branch_name":       branch_name,
            "mgr_id":                 mgr_id,
            "mgr_start_date": mgr_start_date
        }

        return branch_data

    @staticmethod
    def include_client_data():
        client_id = input("Enter client ID: ").strip()
        while not client_id.isdigit():
            client_id = input("Enter client ID correctly e.g.(111): ").strip()

        client_name = input("Enter client name: ").strip().title()
        while not client_name.isascii():
            client_name = input("Enter client name correctly e.g.(example highschool): ").strip().title()

        branch_id = input("Enter branch ID: ").strip()
        while not branch_id.isdigit():
            branch_id = input("Enter branch ID correctly (MAKE SURE BRANCH EXISTS!): ").strip()

        client_data = {
            "client_id":     client_id,
            "client_name": client_name,
            "branch_id":     branch_id
        }

        return client_data

    @staticmethod
    def include_works_with_data():
        emp_id = input("Enter employee ID: ").strip()
        while not emp_id.isdigit():
            emp_id = input("Enter employee ID Correctly e.g.(101): ").strip()

        client_id = input("Enter client ID: ").strip()
        while not client_id.isdigit():
            client_id = input("Enter client ID correctly e.g.(111): ").strip()

        total_sales = input("Enter total sales: ").strip()
        while not total_sales.isdigit():
            total_sales = input("Enter total sales correctly e.g.(140000): ").strip()

        works_with_data = {
            "emp_id":           emp_id,
            "client_id":     client_id,
            "total_sales": total_sales
        }

        return works_with_data

    @staticmethod
    def include_branch_supplier_data():
        branch_id = input("Enter branch ID: ").strip()
        while not branch_id.isdigit():
            branch_id = input("Enter branch ID correctly e.g.(1,2,3,4...): ").strip()

        supplier_name = input("Enter supplier name: ").strip().title()
        while not supplier_name.isascii():
            supplier_name = input("Enter supplier name correctly e.g.(Hammer mill): ").strip().title()

        supply_type = input("Enter supply type: ").strip().title()
        while not branch_id.isdigit():
            supply_type = input("Enter supply type correctly e.g.(paper,custom forms....): ").strip().title()

        branch_supplier_data = {
            "branch_id":         branch_id,
            "supplier_name": supplier_name,
            "supply_type":     supply_type
        }

        return branch_supplier_data
    
    # =====     FETCH DATA HANDLERS      =====
    @staticmethod
    def show_emp_data(emp_data):
        print("-"*30)
        print("SHOW EMPLOYEES DATA")
        print("-"*30)

        for employee in emp_data:
            print(f"""
EMP ID: ({employee["emp_id"]})
EMP NAME: ({employee["first_name"]} {employee["last_name"]})
EMP BIRTH DATA: ({employee["birth_date"]})
EMP SEX: ({employee["sex"]})
EMP SALARY: (${employee["salary"]})
EMP SUPERVISOR ID: ({employee["super_id"]})
""")   
            print("-"*30)

    @staticmethod
    def show_branch_data(branch_data):
        print("-"*30)
        print("SHOW BRANCHES DATA")
        print("-"*30)

        for branch in branch_data:
            print(f"""
BRANCH ID: ({branch["branch_id"]})
BRANCH NAME: ({branch["branch_name"]})
MANAGER ID: ({branch["mgr_id"]})
MANAGER START DATE: ({branch["mgr_start_date"]})
""")
        print("-"*30)

    @staticmethod
    def show_client_data(client_data):
        print("-"*30)
        print("SHOW CLIENTS DATA")
        print("-"*30)

        for client in client_data:
            print(f"""
CLIENT ID: ({client["client_id"]})
CLIENT NAME: ({client["client_name"]})
BRANCH ID: ({client["branch_id"]})
""")
            print("-"*30)

    @staticmethod
    def show_works_with_data(works_with_data):
        print("-"*30)
        print("SHOW WORKS WITH DATA")
        print("-"*30)

        for works_with in works_with_data:
            print(f"""
EMP ID: ({works_with["emp_id"]})
CLIENT ID: ({works_with["client_id"]})
TOTAL SALES: (${works_with["total_sales"]})
""")
            print("-"*30)

    @staticmethod
    def show_branch_supplier_data(branch_supplier_data):
        print("-"*30)
        print("SHOW WORKS WITH DATA")
        print("-"*30)

        for branch_supplier in branch_supplier_data:
            print(f"""
BRANCH ID: ({branch_supplier["branch_id"]})
SUPPLIER NAME: ({branch_supplier["supplier_name"]})
SUPPLY TYPE: ({branch_supplier["supply_type"]})
""")
            print("-"*30)

    # =====     NEW DATA HANDLERS      =====
    @staticmethod
    def update_emp_data():
        updates = []
        values  = []

        emp_id = input("Enter employee ID: ").strip()
        while not emp_id.isdigit():
            emp_id = input("Enter employee ID Correctly e.g.(101): ").strip()

        first_name =         input("New first name (leave blank to skip): ").strip()
        if first_name:
            updates.append("first_name = ?")
            values.append(first_name)

        last_name  =          input("New last name (leave blank to skip): ").strip()
        if last_name:
            updates.append("last_name = ?")
            values.append(last_name)

        birth_date =         input("New birth date (leave blank to skip): ").strip()
        if birth_date:
            updates.append("birth_date = ?")
            values.append(birth_date)

        sex        =                input("New sex (leave blank to skip): ").strip()
        if sex:
            updates.append("sex = ?")
            values.append(sex)

        salary     =             input("New salary (leave blank to skip): ").strip()
        if salary:
            updates.append("salary = ?")
            values.append(salary)

        super_id   =      input("New supervisor ID (leave blank to skip): ").strip()
        if super_id:
            updates.append("super_id = ?")
            values.append(super_id)

        if updates:
            values.append(emp_id)
        
        update_data = {
            "set_clauses": updates,
            "params": values
        }

        return update_data

    @staticmethod
    def update_branch_data():
        updates = []
        values  = []
        
        branch_id = input("Enter branch ID: ").strip()
        while not branch_id.isdigit():
            branch_id = input("Enter branch ID correctly e.g.(1,2,3,4...): ").strip()

        branch_name    =        input("New branch name (leave blank to skip): ").strip()
        if branch_name:
            updates.append("branch_name = ?")
            values.append(branch_name)

        mgr_id         =         input("New manager ID (leave blank to skip): ").strip()
        if mgr_id:
            updates.append("mgr_id = ?")
            values.append(mgr_id)

        mgr_start_date = input("New manager start date (leave blank to skip): ").strip()
        if mgr_start_date:
            updates.append("mgr_start_date = ?")
            values.append(mgr_start_date)

        if updates:
            values.append(branch_id)
        
        update_data = {
            "set_clauses": updates,
            "params": values
        }

        return update_data

    @staticmethod
    def update_client_data():
        updates = []
        values  = []

        client_id = input("Enter client ID: ").strip()
        while not client_id.isdigit():
            client_id = input("Enter client ID correctly e.g.(111): ").strip()

        client_name    = input("New client name (leave blank to skip): ").strip()
        if client_name:
            updates.append("client_name = ?")
            values.append(client_name)

        branch_id      =   input("New branch ID (leave blank to skip): ").strip()
        if branch_id:
            updates.append("branch_id = ?")
            values.append(branch_id)

        if updates:
            values.append(client_id)
        
        update_data = {
            "set_clauses": updates,
            "params": values
        }

        return update_data

    @staticmethod
    def update_works_with_data():
        updates = []
        values  = []

        emp_id = input("Enter employee ID: ").strip()
        while not emp_id.isdigit():
            emp_id = input("Enter employee ID Correctly e.g.(101): ").strip()

        client_id = input("Enter client ID: ").strip()
        while not client_id.isdigit():
            client_id = input("Enter client ID correctly e.g.(111): ").strip()

        total_sales = input("New total sales (leave blank to skip): ").strip()
        if total_sales:
            updates.append("total_sales = ?")
            values.append(total_sales)

        if updates:
            values.extend([emp_id, client_id])


        update_data = {
            "set_clauses": updates,
            "params": values
        }

        return update_data

    @staticmethod
    def update_branch_supplier_data():
        updates = []
        values  = []

        branch_id = input("Enter branch ID: ").strip()
        while not branch_id.isdigit():
            branch_id = input("Enter branch ID correctly e.g.(1,2,3,4...): ").strip()

        supplier_name = input("Enter supplier name: ").strip().title()
        while not supplier_name.isascii():
            supplier_name = input("Enter supplier name correctly e.g.(Hammer mill): ").strip().title()

        supply_type   =     input("New supply type (leave blank to skip): ").strip()
        if supply_type:
            updates.append("supply_type = ?")
            values.append(supply_type)

        if updates:
            values.extend([branch_id, supplier_name])
        
        update_data = {
            "set_clauses": updates,
            "params": values
        }

        return update_data

    # =====     OPERATIONS HANDLERS     =====
    def show_operations(self, operation):
        operations     = get_operation_actions(operation)
        OPERATIONS_MAP = operations_map(operations)

        print(f"\n----- {operation.value.replace("_", " ")} -----")
        for idx, operation in OPERATIONS_MAP.items():
            print(f"\n.{idx}- {operation.value.replace("_", " ").center(30, "-")}")
        print("-"*50)
        
        return OPERATIONS_MAP

    def select_operation(self, operation):
        OPERATIONS_MAP = self.show_operations(operation)

        while True:
            try:
                choice = int(input("\nSelect operation: ").strip())

                if choice in OPERATIONS_MAP:
                    return OPERATIONS_MAP[choice]
                else:
                    print("Invalid choice! Please select a valid operation.")

            except ValueError:
                print("Please enter a number corresponding to the operations.")


    @staticmethod
    def delete_emp_data():
        emp_id = input("Enter employee ID: ").strip()
        while not emp_id.isdigit():
            emp_id = input("Enter employee ID Correctly e.g.(101): ").strip()

        delete_data = {
            "params": make_params(emp_id)
        }

        return delete_data

    @staticmethod
    def delete_branch_data():        
        branch_id = input("Enter branch ID: ").strip()
        while not branch_id.isdigit():
            branch_id = input("Enter branch ID correctly e.g.(1,2,3,4...): ").strip()

        delete_data = {
            "params": make_params(branch_id)
        }

        return delete_data

    @staticmethod
    def delete_client_data():
        client_id = input("Enter client ID: ").strip()
        while not client_id.isdigit():
            client_id = input("Enter client ID correctly e.g.(111): ").strip()

        delete_data = {
            "params": make_params(client_id)
        }

        return delete_data

    @staticmethod
    def delete_works_with_data():
        emp_id = input("Enter employee ID: ").strip()
        while not emp_id.isdigit():
            emp_id = input("Enter employee ID Correctly e.g.(101): ").strip()

        client_id = input("Enter client ID: ").strip()
        while not client_id.isdigit():
            client_id = input("Enter client ID correctly e.g.(111): ").strip()

        delete_data = {
            "params": make_params(emp_id, client_id)
        }

        return delete_data

    @staticmethod
    def delete_branch_supplier_data():
        branch_id = input("Enter branch ID: ").strip()
        while not branch_id.isdigit():
            branch_id = input("Enter branch ID correctly e.g.(1,2,3,4...): ").strip()

        supplier_name = input("Enter supplier name: ").strip().title()
        while not supplier_name.isascii():
            supplier_name = input("Enter supplier name correctly e.g.(Hammer mill): ").strip().title()

        
        delete_data = {
            "params": make_params(branch_id, supplier_name)
        }

        return delete_data
