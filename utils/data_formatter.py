def format_transport_for_display(data):
    """
    Formats a dictionary of transport data into a human-readable string.
    Useful for displaying search results or final recommendations.
    """
    parts = []
    if data.get("mode"):
        parts.append(f"{data['mode'].capitalize()}")
    if data.get("destination"):
        parts.append(f"to {data['destination']}")
    if data.get("expected_departure_time"):
        parts.append(f"at {data['expected_departure_time']}")
    if data.get("platform"):
        parts.append(f"from Platform {data['platform']}")
    if data.get("status"):
        parts.append(f"Status: {data['status']}")
    if data.get("operator"):
        parts.append(f"({data['operator']})")

    return " ".join(parts).strip()

def parse_transport_api_response(api_response_json):
    """
    Parses the raw JSON response from the transport API into a more structured format
    suitable for processing or display.
    """
    # This function would be similar to the logic inside `process_transport_record`
    # in the consumer, but might be more generalized if you fetch from different APIs.
    pass