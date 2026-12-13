"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Find all employee IDs in the message (E### or e###, as whole words)
    found_ids = re.findall(r'\b[Ee]\d{3}\b', text)
    
    # Convert to uppercase for consistent comparison
    found_ids_upper = [id.upper() for id in found_ids]
    asker_id_upper = asker_id.upper()
    
    # Filter to find IDs that are not the asker's own
    other_ids = [id for id in found_ids_upper if id != asker_id_upper]
    
    # If other employee IDs were mentioned, refuse
    if other_ids:
        return {
            "title": "Privacy restriction",
            "reason": "I can only show you your own information."
        }
    
    # Otherwise, allow the message to proceed
    return None
