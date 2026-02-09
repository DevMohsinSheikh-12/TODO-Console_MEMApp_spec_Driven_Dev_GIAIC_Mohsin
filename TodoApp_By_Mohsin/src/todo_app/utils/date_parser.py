"""Utility module for parsing various date formats in the Todo application."""

from datetime import datetime, timedelta
from typing import Optional
import re


def parse_date(date_str: str) -> Optional[datetime]:
    """Parse various date formats into a datetime object.
    
    Supports formats:
    - ISO format: YYYY-MM-DD
    - Natural language: today, tomorrow, yesterday
    - Weekdays: monday, tuesday, etc. (for next occurrence)
    - Relative dates: next friday, etc.
    
    Args:
        date_str: String representing a date in various formats
        
    Returns:
        Parsed datetime object or None if parsing fails
    """
    if not date_str:
        return None
    
    # Convert to lowercase for easier matching
    date_str = date_str.strip().lower()
    
    # Handle ISO format: YYYY-MM-DD
    iso_pattern = r'^(\d{4})-(\d{1,2})-(\d{1,2})$'
    iso_match = re.match(iso_pattern, date_str)
    if iso_match:
        year, month, day = map(int, iso_match.groups())
        try:
            return datetime(year, month, day)
        except ValueError:
            return None
    
    # Handle natural language dates
    today = datetime.now().date()
    
    if date_str == "today":
        return datetime.combine(today, datetime.min.time())
    elif date_str == "tomorrow":
        return datetime.combine(today + timedelta(days=1), datetime.min.time())
    elif date_str == "yesterday":
        return datetime.combine(today - timedelta(days=1), datetime.min.time())
    
    # Handle weekdays
    weekdays = {
        "monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3,
        "friday": 4, "saturday": 5, "sunday": 6
    }
    
    if date_str in weekdays:
        target_weekday = weekdays[date_str]
        current_weekday = today.weekday()
        
        # Calculate days until next occurrence of the target weekday
        days_ahead = target_weekday - current_weekday
        if days_ahead <= 0:  # Target day already happened this week
            days_ahead += 7
        
        target_date = today + timedelta(days=days_ahead)
        return datetime.combine(target_date, datetime.min.time())
    
    # Handle "next [weekday]" format
    next_weekday_pattern = r'^next\s+(\w+)$'
    next_match = re.match(next_weekday_pattern, date_str)
    if next_match:
        weekday = next_match.group(1)
        if weekday in weekdays:
            target_weekday = weekdays[weekday]
            current_weekday = today.weekday()
            
            # Calculate days until next occurrence of the target weekday
            days_ahead = target_weekday - current_weekday
            if days_ahead <= 0:  # Target day already happened this week
                days_ahead += 7
            
            target_date = today + timedelta(days=days_ahead)
            return datetime.combine(target_date, datetime.min.time())
    
    # Handle relative dates like "in 3 days"
    in_days_pattern = r'^in\s+(\d+)\s+days?$'
    in_days_match = re.match(in_days_pattern, date_str)
    if in_days_match:
        days = int(in_days_match.group(1))
        target_date = today + timedelta(days=days)
        return datetime.combine(target_date, datetime.min.time())
    
    # If none of the patterns matched, return None
    return None