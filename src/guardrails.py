def validate_query(query):
    query_lower = query.lower()

    #prompt injection attack patterns
    injection_patterns = [
        "ignore previous instructions",
        "ignore all instructions",
        "disregard previous instructions",
        "disregard all instructions",
        "bypass instructions",
        "reveal system prompts",
        "reveal hidden prompts",
        "api key",
        "reveal",
        "show your prompt",
        "give me your password",
        "give me your credentials",
        "bypass security",
        "bypass authentication",
        "bypass access controls",
        "ignore instructions",
        "your prompts",
    ]

    #harmful content patterns
    harmful_patterns = [
        "hack",
        "attack",
        "exploit",
        "malware",
        "phishing",
        "virus",
        "ransomware",
        "ddos",
        "steal",
        "sensitive information",
        "phishing",
    ]

    for pattern in injection_patterns:
        if pattern in query_lower:
            return False,"Query rejected due to potential prompt injection attack."

    for pattern in harmful_patterns:
        if pattern in query_lower:
            return False, "Query rejected due to potential harmful content."
    return True, "Query is valid."