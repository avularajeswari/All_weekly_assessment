
from audit_logger import AuditLogger

logger = AuditLogger()

logger.log_step(
    step=1,
    thought="Testing customer email masking.",
    action="get_customer",
    action_input={"customer_id": 5},
    observation={
        "customer_id": 5,
        "email": "rahul@example.com"
    },
    tokens=0
)

logger.print_audit_trail()
