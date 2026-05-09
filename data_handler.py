from database.db_handler import DATABASE

db = DATABASE()

class DataHandler():
    def __init__(self):
        pass

    # =====     INSERT DATA HANDLERS     =====
    @staticmethod
    def insert_emp_data(emp_data):
        db.execute_query(
            "INSERT INTO employee "
            "(emp_id, first_name, last_name, birth_date, sex, salary, super_id) "
            "VALUES (?,?,?,?,?,?,?)",
            (
                emp_data["emp_id"],
                emp_data["first_name"],
                emp_data["last_name"],
                emp_data["birth_date"],
                emp_data["sex"],
                emp_data["salary"],
                emp_data["super_id"],
            )
        )

    @staticmethod
    def insert_branch_data(branch_data):
        db.execute_query(
            "INSERT INTO branch " \
            "(branch_id, branch_name, mgr_id, mgr_start_date) " \
            "VALUES (?,?,?,?)",
            (
                branch_data["branch_id"],
                branch_data["branch_name"],
                branch_data["mgr_id"],
                branch_data["mgr_start_date"]
            )
        )

    @staticmethod
    def insert_client_data(client_data):
        db.execute_query(
            "INSERT INTO client " \
            "(client_id, client_name, branch_id) " \
            "VALUES (?,?,?)",
            (
                client_data["client_id"],
                client_data["client_name"],
                client_data["branch_id"]
            )
        )

    @staticmethod
    def insert_works_with_data(works_with_data):
        db.execute_query(
            "INSERT INTO works_with " \
            "(emp_id, client_id, total_sales) " \
            "VALUES (?,?,?)",
            (
                works_with_data["emp_id"],
                works_with_data["client_id"],
                works_with_data["total_sales"]
            )
        )

    @staticmethod
    def insert_branch_supplier_data(branch_supplier_data):
        db.execute_query(
            "INSERT INTO branch_supplier " \
            "(branch_id, supplier_name, supply_type) " \
            "VALUES (?,?,?)",
            (
                branch_supplier_data["branch_id"],
                branch_supplier_data["supplier_name"],
                branch_supplier_data["supply_type"]
            )
        )

    # =====     FETCH DATA HANDLERS      =====
    @staticmethod
    def fetch_emp_data():
        return db.fetch_all("SELECT * FROM employee")

    @staticmethod
    def fetch_branch_data():
        return db.fetch_all("SELECT * FROM branch")

    @staticmethod
    def fetch_client_data():
        return db.fetch_all("SELECT * FROM client")

    @staticmethod
    def fetch_works_with_data():
        return db.fetch_all("SELECT * FROM works_with")

    @staticmethod
    def fetch_branch_supplier_data():
        return db.fetch_all("SELECT * FROM branch_supplier")

    # =====     UPDATE DATA HANDLERS      =====
    @staticmethod
    def update_emp_data(new_emp_data):
        db.execute_query(f"UPDATE employee SET {", ".join(new_emp_data["set_clauses"])} WHERE emp_id = ?"
        , tuple(new_emp_data["params"]))

    @staticmethod
    def update_branch_data(new_branch_data):
        db.execute_query(f"UPDATE branch SET {", ".join(new_branch_data["set_clauses"])} WHERE branch_id = ?"
        , tuple(new_branch_data["params"]))

    @staticmethod
    def update_client_data(new_client_data):
        db.execute_query(f"UPDATE client SET {", ".join(new_client_data["set_clauses"])} WHERE client_id = ?"
        , tuple(new_client_data["params"]))

    @staticmethod
    def update_works_with_data(new_works_with_data):
        db.execute_query(f"UPDATE works_with SET {", ".join(new_works_with_data["set_clauses"])} WHERE emp_id = ?"\
        "AND client_id = ?"
        , tuple(new_works_with_data["params"]))

    @staticmethod
    def update_branch_supplier_data(new_branch_supplier_data):
        db.execute_query(f"UPDATE branch_supplier SET {", ".join(new_branch_supplier_data["set_clauses"])} WHERE branch_id = ?"\
        "AND supplier_name = ?"
        , tuple(new_branch_supplier_data["params"]))

    # =====     DELETE DATA HANDLERS      =====
    @staticmethod
    def delete_emp_data(new_emp_data):
        db.execute_query(f"DELETE FROM employee WHERE emp_id = ?"
        , tuple(new_emp_data["params"]))

    @staticmethod
    def delete_branch_data(new_branch_data):
        db.execute_query(f"DELETE FROM branch WHERE branch_id = ?"
        , tuple(new_branch_data["params"]))

    @staticmethod
    def delete_client_data(new_client_data):
        db.execute_query(f"DELETE FROM client WHERE client_id = ?"
        , tuple(new_client_data["params"]))

    @staticmethod
    def delete_works_with_data(new_works_with_data):
        db.execute_query(f"DELETE FROM works_with WHERE emp_id = ?"\
        "AND client_id = ?"
        , tuple(new_works_with_data["params"]))

    @staticmethod
    def delete_branch_supplier_data(new_branch_supplier_data):
        db.execute_query(f"DELETE FROM branch_supplier WHERE branch_id = ?"\
        "AND supplier_name = ?"
        , tuple(new_branch_supplier_data["params"]))
