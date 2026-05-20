import json
from datetime import datetime

def generate_failure_log(row):

    log = {

        "run_id": row["regression_id"],

        "timestamp": datetime.now().isoformat(),

        "test_name": row["test_name"],

        "status": "FAIL" if row["result"]==1 else "PASS",

        "hardware_context":{

            "module":row["module"]
        },

        "error_details":{

            "assertions_failed":row["assertions_failed"],
            "prior_failures":row["prior_failures"]
        }
    }

    return json.dumps(log,indent=2)