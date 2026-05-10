from operations_enum import OperationsEnum

OPERATIONS_CONFIG = {
    # ====          OPERATIONS          ====
    OperationsEnum.ADD_DATA : {
        "DATA_SOURCE": False,
        "DATA_OPERATION": False,

        "SYSTEM_OPERATION": True
    },

    OperationsEnum.SHOW_DATA_DETAILS: {
        "DATA_SOURCE": False,
        "DATA_OPERATION": False,

        "SYSTEM_OPERATION": True
    },

    OperationsEnum.UPDATE_DATA: {
        "DATA_SOURCE": False,
        "DATA_OPERATION": False,

        "SYSTEM_OPERATION": True
    },

    OperationsEnum.DELETE_DATA: {
        "DATA_SOURCE": False,
        "DATA_OPERATION": False,

        "SYSTEM_OPERATION": True
    },

    OperationsEnum.NAV_BACK: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": False,

        "SYSTEM_OPERATION": False
    },

    # ==== ADD DATA OPERATIONS ====
    OperationsEnum.ADD_EMPLOYEE_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.ADD_BRANCH_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.ADD_CLIENT_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.ADD_WORKS_WITH_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.ADD_BRANCH_SUPPLIER_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    # ==== SHOW DATA DETAILS OPERATIONS ====
    OperationsEnum.SHOW_EMPLOYEES_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.SHOW_BRANCHES_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.SHOW_CLIENTS_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.SHOW_WORKS_WITH_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.SHOW_BRANCHES_SUPPLIERS_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },
    
    # ==== UPDATE DATA OPERATIONS ====
    OperationsEnum.UPDATE_EMPLOYEE_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.UPDATE_BRANCH_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.UPDATE_CLIENT_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.UPDATE_WORKS_WITH_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.UPDATE_BRANCH_SUPPLIER_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },
    
    # ==== DELETE DATA OPERATIONS ====
    OperationsEnum.DELETE_EMPLOYEE_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.DELETE_BRANCH_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.DELETE_CLIENT_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.DELETE_WORKS_WITH_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },

    OperationsEnum.DELETE_BRANCH_SUPPLIER_DATA: {
        "DATA_SOURCE": True,
        "DATA_OPERATION": True,

        "SYSTEM_OPERATION": False
    },
    
}