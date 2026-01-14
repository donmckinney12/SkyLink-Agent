from tools import get_flight_status, track_baggage


def test_airline_tools():
    print("Testing SkyLink Tools...")

    # Test 1: Valid Flight
    flight = get_flight_status("AA123")
    assert "On Time" in str(flight), "Flight status check failed!"
    print("✅ Flight Status Tool: Pass")

    # Test 2: Valid Baggage
    bag = track_baggage("BK9922")
    assert "loaded onto flight AA123" in bag, "Baggage tracking failed!"
    print("✅ Baggage Tracking Tool: Pass")

    # Test 3: Invalid Input
    invalid = get_flight_status("NONEXISTENT")
    assert invalid == "Flight number not found.", "Error handling failed!"
    print("✅ Error Handling: Pass")


if __name__ == "__main__":
    test_airline_tools()