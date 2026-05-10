from enum import Enum

class OperationsEnum(Enum):
    OPERATIONS = "OPERATIONS"

    # ====                  OPERATIONS                  ====
    ADD_DATA          =          "ADD_DATA_OPERATION"
    SHOW_DATA_DETAILS = "SHOW_DATA_DETAILS_OPERATION"
    UPDATE_DATA       =       "UPDATE_DATA_OPERATION"
    DELETE_DATA       =       "DELETE_DATA_OPERATION"
    NAV_BACK          =               "NAVIGATE_BACK"

    # ====              ADD DATA OPERATIONS             ====
    ADD_EMPLOYEE_DATA        =        "ADD_EMPLOYEE_DATA"
    ADD_BRANCH_DATA          =          "ADD_BRANCH_DATA"
    ADD_CLIENT_DATA          =          "ADD_CLIENT_DATA"
    ADD_WORKS_WITH_DATA      =      "ADD_WORKS_WITH_DATA"
    ADD_BRANCH_SUPPLIER_DATA = "ADD_BRANCH_SUPPLIER_DATA"

    # ====         SHOW DATA DETAILS OPERATIONS         ====
    SHOW_EMPLOYEES_DATA          =          "SHOW_EMPLOYEES_DATA"
    SHOW_BRANCHES_DATA           =           "SHOW_BRANCHES_DATA"
    SHOW_CLIENTS_DATA            =            "SHOW_CLIENTS_DATA"
    SHOW_WORKS_WITH_DATA         =         "SHOW_WORKS_WITH_DATA"
    SHOW_BRANCHES_SUPPLIERS_DATA = "SHOW_BRANCHES_SUPPLIERS_DATA"

    # ====            UPDATE DATA OPERATIONS            ====
    UPDATE_EMPLOYEE_DATA        =        "UPDATE_EMPLOYEE_DATA"
    UPDATE_BRANCH_DATA          =          "UPDATE_BRANCH_DATA"
    UPDATE_CLIENT_DATA          =          "UPDATE_CLIENT_DATA"
    UPDATE_WORKS_WITH_DATA      =      "UPDATE_WORKS_WITH_DATA"
    UPDATE_BRANCH_SUPPLIER_DATA = "UPDATE_BRANCH_SUPPLIER_DATA"

    # ====             DELETE DATA OPERATIONS           ====
    DELETE_EMPLOYEE_DATA        =        "DELETE_EMPLOYEE_DATA"
    DELETE_BRANCH_DATA          =          "DELETE_BRANCH_DATA"
    DELETE_CLIENT_DATA          =          "DELETE_CLIENT_DATA"
    DELETE_WORKS_WITH_DATA      =      "DELETE_WORKS_WITH_DATA"
    DELETE_BRANCH_SUPPLIER_DATA = "DELETE_BRANCH_SUPPLIER_DATA"


OPERATIONS_ACTIONS = {
    # ====     OPERATIONS      ====
    OperationsEnum.OPERATIONS: [
        OperationsEnum.ADD_DATA,
        OperationsEnum.SHOW_DATA_DETAILS,
        OperationsEnum.UPDATE_DATA,
        OperationsEnum.DELETE_DATA,
        OperationsEnum.NAV_BACK
    ],

    # ==== ADD DATA OPERATIONS ====
    OperationsEnum.ADD_DATA: [
        OperationsEnum.ADD_EMPLOYEE_DATA,
        OperationsEnum.ADD_BRANCH_DATA,
        OperationsEnum.ADD_CLIENT_DATA,
        OperationsEnum.ADD_WORKS_WITH_DATA,
        OperationsEnum.ADD_BRANCH_SUPPLIER_DATA,
        OperationsEnum.NAV_BACK
    ],

    # ==== SHOW DATA DETAILS OPERATIONS ====
    OperationsEnum.SHOW_DATA_DETAILS: [
        OperationsEnum.SHOW_EMPLOYEES_DATA,
        OperationsEnum.SHOW_BRANCHES_DATA,
        OperationsEnum.SHOW_CLIENTS_DATA,
        OperationsEnum.SHOW_WORKS_WITH_DATA,
        OperationsEnum.SHOW_BRANCHES_SUPPLIERS_DATA,
        OperationsEnum.NAV_BACK
    ],

    # ==== UPDATE DATA OPERATIONS ====
    OperationsEnum.UPDATE_DATA: [
        OperationsEnum.UPDATE_EMPLOYEE_DATA,
        OperationsEnum.UPDATE_BRANCH_DATA,
        OperationsEnum.UPDATE_CLIENT_DATA,
        OperationsEnum.UPDATE_WORKS_WITH_DATA,
        OperationsEnum.UPDATE_BRANCH_SUPPLIER_DATA,
        OperationsEnum.NAV_BACK
    ],

    # ==== DELETE DATA OPERATIONS ====
    OperationsEnum.DELETE_DATA: [
        OperationsEnum.DELETE_EMPLOYEE_DATA,
        OperationsEnum.DELETE_BRANCH_DATA,
        OperationsEnum.DELETE_CLIENT_DATA,
        OperationsEnum.DELETE_WORKS_WITH_DATA,
        OperationsEnum.DELETE_BRANCH_SUPPLIER_DATA,
        OperationsEnum.NAV_BACK
    ]

}

def get_operation_actions(operation: str):
    if operation not in OPERATIONS_ACTIONS:
        raise ValueError(f"Invalid Operation: {operation}")
    return OPERATIONS_ACTIONS[operation]