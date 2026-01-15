def get_definitions():
    """
    Returns inventory definitions with available quantities.
    In a real application, this would fetch from a database or configuration.
    """
    return {
        "items": [
            {
                "item_id": "item_001",
                "available_qty": 10,
                "description": "Sample item 1"
            },
            {
                "item_id": "item_002", 
                "available_qty": 5,
                "description": "Sample item 2"
            },
            {
                "item_id": "item_003",
                "available_qty": 15,
                "description": "Sample item 3"
            }
        ]
    }