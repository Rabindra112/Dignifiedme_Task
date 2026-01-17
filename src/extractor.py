
def extract_information(text, file):
    result = {
        "meta": {
            "input_types": [],
            "confidence_score": 0.7
        },
        "intent": {
            "summary": None,
            "domain": None
        },
        "functional_requirements": [],
        "technical_constraints": [],
        "expected_outputs": [],
        "open_questions": [],
        "rejection_reason": None
    }

    if text:
        result["meta"]["input_types"].append("text")
        lowered = text.lower()

        # Intent detection
        if any(word in lowered for word in ["build", "design", "create", "develop"]):
            result["intent"]["summary"] = text[:120]
        else:
            result["intent"]["summary"] = text[:120]

        # Domain detection
        if "app" in lowered or "mobile" in lowered:
            result["intent"]["domain"] = "Mobile Application"
        elif "website" in lowered or "web" in lowered:
            result["intent"]["domain"] = "Web Application"
        else:
            result["intent"]["domain"] = "General Software"

        # Requirements extraction (rule-based)
        for word in ["login", "authentication", "dashboard", "api", "payment"]:
            if word in lowered:
                result["functional_requirements"].append(word)

        # Constraints
        for word in ["must", "should", "no backend", "offline"]:
            if word in lowered:
                result["technical_constraints"].append(word)

        # Expected outputs
        if "design" in lowered:
            result["expected_outputs"].append("UI Design")
        if "api" in lowered:
            result["expected_outputs"].append("API Specification")

    if file:
        result["meta"]["input_types"].append(file.content_type)

    if not text and not file:
        result["rejection_reason"] = "Empty or irrelevant input."

    if not result["expected_outputs"]:
        result["open_questions"].append("Expected outputs not clearly specified.")

    return result
