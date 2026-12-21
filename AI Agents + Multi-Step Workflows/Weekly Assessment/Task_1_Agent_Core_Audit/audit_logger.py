
import json
import re
import uuid
from pathlib import Path
from datetime import datetime, timezone


class AuditLogger:

    def __init__(self):
        self.run_id = str(uuid.uuid4())

        self.log_file = Path("audit_logs/audit.jsonl")

        # Create audit_logs folder if it does not exist
        self.log_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

    def mask_emails(self, text):
        """Mask email addresses before saving logs."""

        pattern = r'[\w.+-]+@[\w.-]+\.\w+'

        return re.sub(
            pattern,
            '***@***.***',
            str(text)
        )

    def log_step(
        self,
        step,
        thought,
        action,
        action_input,
        observation,
        tokens=0
    ):
        """Save each agent step as one JSONL record."""

        record = {
            "run_id": self.run_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "step": step,
            "thought": thought,
            "action": action,
            "action_input": action_input,
            "observation": observation,
            "tokens": tokens
        }

        # Convert record to JSON and mask email addresses
        safe_record = self.mask_emails(
            json.dumps(record)
        )

        with open(
            self.log_file,
            "a",
            encoding="utf-8"
        ) as file:

            file.write(safe_record + "\n")

        print("Audit log saved.")

    def print_audit_trail(self):
        """Print all audit records from the current run."""

        print("\n========== FULL AUDIT TRAIL ==========")

        if not self.log_file.exists():
            print("No audit log found.")
            return

        with open(
            self.log_file,
            "r",
            encoding="utf-8"
        ) as file:

            for line in file:

                if not line.strip():
                    continue

                record = json.loads(line)

                # Print only this agent run
                if record.get("run_id") == self.run_id:
                    print(json.dumps(record, indent=4))

        print("========== END AUDIT TRAIL ==========")
