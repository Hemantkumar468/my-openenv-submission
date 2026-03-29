def calculate_score(task_id: str, action: dict, ground_truth: dict) -> float:
    score = 0.0
    
    # Category Check (30%)
    if action.get("category") == ground_truth.get("category"):
        score += 0.3
        
    # Math/Refund Check (50%)
    if abs(action.get("refund_amount", 0) - ground_truth.get("refund", 0)) < 0.01:
        score += 0.5
        
    # Reasoning Length (20%)
    if len(action.get("reasoning", "")) > 20:
        score += 0.2
        
    return round(score, 2)