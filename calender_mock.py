from datetime import datetime, timedelta
import time

def mock_create_calendar_event(event_title, days_from_now=7, notes=""):
    """
    Mock function to simulate creating calendar event
    """
    # Calculate future date
    future_date = datetime.now() + timedelta(days=days_from_now)
    
    print(f"\n{'='*60}")
    print("[MOCK CALENDAR API] Creating Event...")
    print(f"{'='*60}")
    print(f"Event: {event_title}")
    print(f"Scheduled for: {future_date.strftime('%Y-%m-%d %H:%M')}")
    print(f"Notes: {notes[:50]}..." if notes else "Notes: None")
    print(f"{'='*60}")
    
    # Simulate API delay
    time.sleep(0.5)
    
    # Return mock success response
    return {
        "status": "created",
        "event_id": f"mock_event_{int(time.time())}",
        "event_link": f"https://calendar.google.com/event/mock_{int(time.time())}",
        "scheduled_time": future_date.isoformat(),
        "mock_note": "In production, this would create real Google Calendar event"
    }

def generate_followup_notes(company_name, job_title, cover_letter_sent_date):
    """
    Generate intelligent follow-up notes
    """
    notes = f"""
    Follow-up for: {job_title} at {company_name}
    Cover letter sent: {cover_letter_sent_date}
    
    Suggested follow-up script:
    "Hello, I recently applied for the {job_title} position and wanted to reiterate my interest. 
    My experience aligns well with your requirements.
    Would it be possible to schedule a brief discussion?"
    
    Prepared by CoverCraft Agent
    """
    
    return notes

if __name__ == "__main__":
    print("Calendar Mock module is ready!")