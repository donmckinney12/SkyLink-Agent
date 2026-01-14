import datetime

def get_flight_status(flight_number: str):
    """Retrieves real-time status for a specific flight number."""
    # Mock data - in production, this hits an API
    db = {
        "AA123": {"status": "On Time", "gate": "K15", "city": "Chicago (ORD)"},
        "UA456": {"status": "Delayed", "gate": "B2", "city": "Chicago (ORD)"}
    }
    return db.get(flight_number.upper(), "Flight number not found.")

def track_baggage(pnr: str):
    """Provides the current location of luggage given a 6-digit PNR code."""
    db = {
        "BK9922": "Currently being loaded onto flight AA123 at ORD.",
        "XL5541": "Arrived at Baggage Claim 4 in Los Angeles (LAX)."
    }
    return db.get(pnr.upper(), "No baggage record found for that code.")

# This list is what we pass to the Gemini Model
airline_tools = [get_flight_status, track_baggage]