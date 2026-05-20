import joblib
import os
import pandas as pd

# Get the directory of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

# Load model once
_model_data = joblib.load(os.path.join(project_root, "models", "rtl_failure_prediction_model.pkl"))
model = _model_data["model"]
features = _model_data["features"]

def predict_failure(row_data):
    """
    Predict failure probability for a given test run.
    
    Args:
        row_data: DataFrame row or dict with test configuration
        
    Returns:
        Prediction array from the model
    """
    if isinstance(row_data, pd.DataFrame):
        # If it's a DataFrame, use the first row
        row = row_data.iloc[0]
    else:
        row = row_data
    
    # Create sample with all required features for one-hot encoded model
    sample = pd.DataFrame({
        "regression_id": [row.get("regression_id", 1)],
        "seed": [row.get("seed", 42)],
        "code_coverage": [row.get("code_coverage", 70)],
        "functional_coverage": [row.get("functional_coverage", 65)],
        "assertions_failed": [row.get("assertions_failed", 2)],
        "simulation_time": [row.get("simulation_time", 200)],
        "lines_modified": [row.get("lines_modified", 120)],
        "prior_failures": [row.get("prior_failures", 5)],
        "engineer_experience": [row.get("engineer_experience", 3)],
        "risk_score": [row.get("risk_score", 120*0.3 + 5*2 + 2*3)],
        "test_name_bus_protocol_test": [row.get("test_name_bus_protocol_test", 0)],
        "test_name_cache_eviction_test": [row.get("test_name_cache_eviction_test", 0)],
        "test_name_dma_transfer_test": [row.get("test_name_dma_transfer_test", 0)],
        "test_name_interrupt_test": [row.get("test_name_interrupt_test", 0)],
        "test_name_memory_stress_test": [row.get("test_name_memory_stress_test", 0)],
        "test_name_pipeline_test": [row.get("test_name_pipeline_test", 0)],
        "module_Bus_Interface": [row.get("module_Bus_Interface", 0)],
        "module_Cache_Controller": [row.get("module_Cache_Controller", 0)],
        "module_DMA_Engine": [row.get("module_DMA_Engine", 0)],
        "module_Instruction_Decoder": [row.get("module_Instruction_Decoder", 0)],
        "module_Interrupt_Controller": [row.get("module_Interrupt_Controller", 0)],
        "module_Memory_Controller": [row.get("module_Memory_Controller", 0)],
        "error_type_Deadlock": [row.get("error_type_Deadlock", 0)],
        "error_type_Overflow": [row.get("error_type_Overflow", 0)],
        "error_type_Protocol Error": [row.get("error_type_Protocol Error", 0)],
        "error_type_Timing Violation": [row.get("error_type_Timing Violation", 0)]
    })
    
    return model.predict(sample)


# Test code
if __name__ == "__main__":
    sample = pd.DataFrame({
        "regression_id": [1],
        "seed": [42],
        "code_coverage": [70],
        "functional_coverage": [65],
        "assertions_failed": [2],
        "simulation_time": [200],
        "lines_modified": [120],
        "prior_failures": [5],
        "engineer_experience": [3],
        "risk_score": [120*0.3 + 5*2 + 2*3],
        "test_name_bus_protocol_test": [1],
        "test_name_cache_eviction_test": [0],
        "test_name_dma_transfer_test": [0],
        "test_name_interrupt_test": [0],
        "test_name_memory_stress_test": [0],
        "test_name_pipeline_test": [0],
        "module_Bus_Interface": [1],
        "module_Cache_Controller": [0],
        "module_DMA_Engine": [0],
        "module_Instruction_Decoder": [0],
        "module_Interrupt_Controller": [0],
        "module_Memory_Controller": [0],
        "error_type_Deadlock": [1],
        "error_type_Overflow": [0],
        "error_type_Protocol Error": [0],
        "error_type_Timing Violation": [0]
    })

    prediction = predict_failure(sample)
    print("Prediction:", prediction)