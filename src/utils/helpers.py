def format_timestamp(timestamp):
    """Format a timestamp into a readable string."""
    from datetime import datetime
    return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

def calculate_percentage(part, whole):
    """Calculate the percentage of a part relative to the whole."""
    if whole == 0:
        return 0
    return (part / whole) * 100

def flatten_list(nested_list):
    """Flatten a nested list into a single list."""
    return [item for sublist in nested_list for item in sublist]

def get_unique_items(items):
    """Return a list of unique items from a list."""
    return list(set(items))