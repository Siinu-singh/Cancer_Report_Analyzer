import re

def extract_scores(text):
    """Extract Apo10, TKTL1, and PanTum scores from medical report text."""
    scores = {
        'apo10': None,
        'tktl1': None,
        'pantum_total': None
    }
    
    # Extract Apo10 Score
    apo10_patterns = [
        r'Apo10\s+Score:\s*(\d+)',
        r'Apo10\s+Score\s+(\d+)'
    ]
    
    for pattern in apo10_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            scores['apo10'] = int(match.group(1))
            break

    # Extract TKTL1 Score
    tktl1_patterns = [
        r'TKTL1\s+Score:\s*(\d+)',
        r'TKTL1\s+Score\s+(\d+)'
    ]
    
    for pattern in tktl1_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            scores['tktl1'] = int(match.group(1))
            break

    # Extract PanTum Total Score
    pantum_patterns = [
        r'PanTum\s+Score\s*\(Total\):\s*(\d+)',
        r'P\s+um\s+Sc\s+e\s+\(Total\)\s+(\d+)',
        r'PanTum\s+Score\s+(\d{3})'
    ]
    
    for pattern in pantum_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            scores['pantum_total'] = int(match.group(1))
            break

    return scores

def classify_result(pantum_total):
    """Classify cancer risk based on PanTum score."""
    if pantum_total is None:
        return "INCONCLUSIVE", "PanTum score not found"
    if pantum_total >= 260:
        return "POSITIVE", "PanTum score >= 260"
    else:
        return "NEGATIVE", "PanTum score < 260"
    
def process_report(text):
    """Process medical report text and return classification result."""
    scores = extract_scores(text)
    prediction, reason = classify_result(scores['pantum_total'])
    
    return {
        'prediction': prediction,
        'reason': reason,
        'scores': scores,
        'rule_applied': "POSITIVE if PanTum Score >= 260, otherwise NEGATIVE"
    }