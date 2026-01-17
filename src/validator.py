
def validate_prompt(prompt):
    if prompt["rejection_reason"]:
        return prompt

    if not prompt["intent"]["summary"]:
        prompt["rejection_reason"] = "Missing core intent."
        return prompt

    if not prompt["meta"]["input_types"]:
        prompt["rejection_reason"] = "No valid input detected."
        return prompt

    return prompt
