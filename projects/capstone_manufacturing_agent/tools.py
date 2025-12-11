# Example tools for the capstone agent.

def oee(availability: float, performance: float, quality: float) -> float:
    """Compute Overall Equipment Effectiveness (OEE) as a percentage."""
    return availability * performance * quality * 100.0