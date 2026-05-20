import pandas as pd
import numpy as np

np.random.seed(42)

n = 50000

modules = [
    "ALU",
    "Instruction_Decoder",
    "Memory_Controller",
    "Cache_Controller",
    "Bus_Interface",
    "DMA_Engine",
    "Interrupt_Controller"
]

tests = [
    "memory_stress_test",
    "cache_eviction_test",
    "interrupt_test",
    "dma_transfer_test",
    "alu_overflow_test",
    "pipeline_test",
    "bus_protocol_test"
]

errors = [
    "None",
    "Assertion Failure",
    "Timing Violation",
    "Protocol Error",
    "Overflow",
    "Deadlock"
]

data = {
    "regression_id": np.random.randint(1000, 2000, n),
    "test_name": np.random.choice(tests, n),
    "module": np.random.choice(modules, n),
    "seed": np.random.randint(1, 100000, n),
    "code_coverage": np.random.uniform(50, 100, n),
    "functional_coverage": np.random.uniform(40, 100, n),
    "assertions_failed": np.random.randint(0, 5, n),
    "simulation_time": np.random.uniform(20, 500, n),
    "lines_modified": np.random.randint(0, 200, n),
    "prior_failures": np.random.randint(0, 10, n),
    "engineer_experience": np.random.randint(1, 10, n),
    "error_type": np.random.choice(errors, n)
}

df = pd.DataFrame(data)

# realistic failure probability
failure_score = (
    (100 - df["code_coverage"]) * 0.03
    + (100 - df["functional_coverage"]) * 0.02
    + df["lines_modified"] * 0.01
    + df["prior_failures"] * 0.3
    + df["assertions_failed"] * 0.4
)

df["result"] = (failure_score > 4).astype(int)

df.to_csv("rtl_verification_dataset.csv", index=False)

print("Dataset generated:", df.shape)