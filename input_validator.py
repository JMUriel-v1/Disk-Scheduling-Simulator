"""
MEMBER 1: Input and validation
Turns raw user input (strings) into clean data, or returns an error message.
This file never prints anything. It only returns.
"""

VALID_DIRECTIONS = ("up", "down")


def parse_int(text, field_name):
    """Convert text to int. Returns (value, error)."""
    text = str(text).strip()
    if text == "":
        return None, f"{field_name} cannot be empty."
    try:
        return int(text), None
    except ValueError:
        return None, f"{field_name} must be a whole number (no letters, symbols, or decimals)."


def parse_queue(queue_text):
    """Convert '98, 183, 37' (commas or spaces) into [98, 183, 37]. Returns (list, error)."""
    cleaned = str(queue_text).replace(",", " ").split()
    if not cleaned:
        return None, "Request queue cannot be empty."
    queue = []
    for item in cleaned:
        try:
            queue.append(int(item))
        except ValueError:
            return None, f"'{item}' is not a valid cylinder number. Use whole numbers only."
    return queue, None


def validate(head_text, queue_text, min_text, max_text, direction):
    """
    Validate everything.
    Returns (data, error):
      - on success: (dict, None)
      - on failure: (None, "error message")
    The dict has keys: head, queue, min, max, direction
    """
    disk_min, err = parse_int(min_text, "Disk minimum")
    if err:
        return None, err
    disk_max, err = parse_int(max_text, "Disk maximum")
    if err:
        return None, err
    if disk_min >= disk_max:
        return None, "Disk minimum must be less than disk maximum."

    head, err = parse_int(head_text, "Initial head position")
    if err:
        return None, err
    if not (disk_min <= head <= disk_max):
        return None, f"Initial head ({head}) must be between {disk_min} and {disk_max}."

    queue, err = parse_queue(queue_text)
    if err:
        return None, err
    for cyl in queue:
        if not (disk_min <= cyl <= disk_max):
            return None, f"Cylinder {cyl} is outside the disk range ({disk_min} to {disk_max})."

    direction = str(direction).strip().lower()
    if direction not in VALID_DIRECTIONS:
        return None, "Direction must be 'up' or 'down'."

    # Duplicates are kept: each request is served separately (0 movement if already there).
    return {
        "head": head,
        "queue": queue,
        "min": disk_min,
        "max": disk_max,
        "direction": direction,
    }, None
