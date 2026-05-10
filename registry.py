from operations_enum import OperationsEnum

class Registry:
    def __init__(self, controller):
        self.controller = controller
        self.operations_enum = OperationsEnum

    def data_source_handlers(self):
        DATA_SOURCE_HANDLERS = {
            # =====                                 INCLUDE DATA HANDLERS                                     =====

            self.operations_enum.ADD_EMPLOYEE_DATA       :             self.controller.interface.include_emp_data,
            self.operations_enum.ADD_BRANCH_DATA         :          self.controller.interface.include_branch_data,
            self.operations_enum.ADD_CLIENT_DATA         :          self.controller.interface.include_client_data,
            self.operations_enum.ADD_WORKS_WITH_DATA     :      self.controller.interface.include_works_with_data,
            self.operations_enum.ADD_BRANCH_SUPPLIER_DATA: self.controller.interface.include_branch_supplier_data,

            # =====                                 FETCH DATA HANDLERS                                     =====
            self.operations_enum.SHOW_EMPLOYEES_DATA         :             self.controller.data_handler.fetch_emp_data,
            self.operations_enum.SHOW_BRANCHES_DATA          :          self.controller.data_handler.fetch_branch_data,
            self.operations_enum.SHOW_CLIENTS_DATA           :          self.controller.data_handler.fetch_client_data,
            self.operations_enum.SHOW_WORKS_WITH_DATA        :      self.controller.data_handler.fetch_works_with_data,
            self.operations_enum.SHOW_BRANCHES_SUPPLIERS_DATA: self.controller.data_handler.fetch_branch_supplier_data,

            # =====                                  NEW DATA HANDLERS                                      =====
            self.operations_enum.UPDATE_EMPLOYEE_DATA       :             self.controller.interface.update_emp_data,
            self.operations_enum.UPDATE_BRANCH_DATA         :          self.controller.interface.update_branch_data,
            self.operations_enum.UPDATE_CLIENT_DATA         :          self.controller.interface.update_client_data,
            self.operations_enum.UPDATE_WORKS_WITH_DATA     :      self.controller.interface.update_works_with_data,
            self.operations_enum.UPDATE_BRANCH_SUPPLIER_DATA: self.controller.interface.update_branch_supplier_data,

            # =====                                  DELETE DATA HANDLERS                                      =====
            self.operations_enum.DELETE_EMPLOYEE_DATA       :             self.controller.interface.delete_emp_data,
            self.operations_enum.DELETE_BRANCH_DATA         :          self.controller.interface.delete_branch_data,
            self.operations_enum.DELETE_CLIENT_DATA         :          self.controller.interface.delete_client_data,
            self.operations_enum.DELETE_WORKS_WITH_DATA     :      self.controller.interface.delete_works_with_data,
            self.operations_enum.DELETE_BRANCH_SUPPLIER_DATA: self.controller.interface.delete_branch_supplier_data,
            
            self.operations_enum.NAV_BACK                   :     self.controller.system_context.nav_back_operation
        }
        return DATA_SOURCE_HANDLERS

    def data_operation_handlers(self):
        DATA_OPERATION_HANDLERS = {
            # =====                                 INSERT DATA HANDLERS                                     =====
            self.operations_enum.ADD_EMPLOYEE_DATA       :             self.controller.data_handler.insert_emp_data,
            self.operations_enum.ADD_BRANCH_DATA         :          self.controller.data_handler.insert_branch_data,
            self.operations_enum.ADD_CLIENT_DATA         :          self.controller.data_handler.insert_client_data,
            self.operations_enum.ADD_WORKS_WITH_DATA     :      self.controller.data_handler.insert_works_with_data,
            self.operations_enum.ADD_BRANCH_SUPPLIER_DATA: self.controller.data_handler.insert_branch_supplier_data,

            # =====                                 SHOW DATA HANDLERS                                     =====
            self.operations_enum.SHOW_EMPLOYEES_DATA         :             self.controller.interface.show_emp_data,
            self.operations_enum.SHOW_BRANCHES_DATA          :          self.controller.interface.show_branch_data,
            self.operations_enum.SHOW_CLIENTS_DATA           :          self.controller.interface.show_client_data,
            self.operations_enum.SHOW_WORKS_WITH_DATA        :      self.controller.interface.show_works_with_data,
            self.operations_enum.SHOW_BRANCHES_SUPPLIERS_DATA: self.controller.interface.show_branch_supplier_data,

            # =====                                 UPDATE DATA HANDLERS                                   =====
            self.operations_enum.UPDATE_EMPLOYEE_DATA       :             self.controller.data_handler.update_emp_data,
            self.operations_enum.UPDATE_BRANCH_DATA         :          self.controller.data_handler.update_branch_data,
            self.operations_enum.UPDATE_CLIENT_DATA         :          self.controller.data_handler.update_client_data,
            self.operations_enum.UPDATE_WORKS_WITH_DATA     :      self.controller.data_handler.update_works_with_data,
            self.operations_enum.UPDATE_BRANCH_SUPPLIER_DATA: self.controller.data_handler.update_branch_supplier_data,

            # =====                                 DELETE DATA HANDLERS                                   =====
            self.operations_enum.DELETE_EMPLOYEE_DATA       :             self.controller.data_handler.delete_emp_data,
            self.operations_enum.DELETE_BRANCH_DATA         :          self.controller.data_handler.delete_branch_data,
            self.operations_enum.DELETE_CLIENT_DATA         :          self.controller.data_handler.delete_client_data,
            self.operations_enum.DELETE_WORKS_WITH_DATA     :      self.controller.data_handler.delete_works_with_data,
            self.operations_enum.DELETE_BRANCH_SUPPLIER_DATA: self.controller.data_handler.delete_branch_supplier_data,
        }
        return DATA_OPERATION_HANDLERS

    def system_operation_handler(self):
        return self.controller.system_context.change_context_operation

        # SYSTEM_OPERATION_HANDLERS = {
        #     self.operations_enum.ADD_DATA         : self.controller.system_context.change_context_operation,
        #     self.operations_enum.SHOW_DATA_DETAILS: self.controller.system_context.change_context_operation,
        #     self.operations_enum.UPDATE_DATA      : self.controller.system_context.change_context_operation,
        #     self.operations_enum.DELETE_DATA      : self.controller.system_context.change_context_operation,
        #     self.operations_enum.NAV_BACK         :       self.controller.system_context.nav_back_operation
        # }
        # return SYSTEM_OPERATION_HANDLERS


