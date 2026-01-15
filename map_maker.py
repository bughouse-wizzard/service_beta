def get_definitions(item_id):
    """
    Returns inventory definitions for a given item ID.
    
    Args:
        item_id: The ID of the inventory item
        
    Returns:
        dict: A dictionary containing item definitions including available quantity
    """
    # Simulating a database lookup for item definitions
    # In a real app, this would query a definitions database
    return {
        "item_id": item_id,
        "available_qty": 5,  # Using available_qty instead of stock
        "description": "Sample inventory item",
        "category": "general",
        "unit": "pieces"
    }