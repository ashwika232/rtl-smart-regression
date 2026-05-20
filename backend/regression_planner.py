import numpy as np

def smart_regression_plan(df, time_budget):
    """
    Generate a smart regression test plan based on risk factors.
    
    Args:
        df: DataFrame with test results
        time_budget: Maximum time budget for regression tests
        
    Returns:
        Tuple of (selected_tests, total_runtime)
    """
    # Calculate a failure risk score for each test based on available metrics
    df_copy = df.copy()
    
    # Create a risk score combining multiple factors
    df_copy["risk_score"] = (
        df_copy["prior_failures"] * 2 +  # Weight prior failures
        df_copy["assertions_failed"] * 1.5 +  # Weight assertions failed
        (100 - df_copy["code_coverage"]) * 0.5 +  # Lower coverage = more risk
        (100 - df_copy["functional_coverage"]) * 0.3 +  # Lower func coverage = more risk
        df_copy["result"] * 5  # Recent failures = high priority
    )
    
    # Sort by risk score descending (highest risk first)
    sorted_df = df_copy.sort_values(
        by="risk_score",
        ascending=False
    )
    
    selected = []
    runtime = 0
    
    for i, row in sorted_df.iterrows():
        # Simulate test runtime between 20-120 seconds
        test_time = np.random.randint(20, 120)
        
        if runtime + test_time <= time_budget:
            selected.append(row["test_name"])
            runtime += test_time
    
    return selected, runtime