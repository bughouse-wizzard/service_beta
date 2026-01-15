"""
Map Maker Module
Handles data mapping and definitions for the service_alpha application.
"""

def get_definitions(data_source=None):
    """
    Get field definitions for the application.
    Handles available_qty field mapping (previously stock).
    
    Args:
        data_source (dict, optional): Source data to analyze for field definitions.
    
    Returns:
        dict: Field definitions with mappings and metadata.
    """
    # Base definitions
    definitions = {
        "fields": {
            "item_id": {
                "type": "string",
                "required": True,
                "description": "Unique identifier for the item"
            },
            "available_qty": {
                "type": "integer",
                "required": True,
                "description": "Available quantity for ordering (previously stock)",
                "min_value": 0,
                "mapping": {
                    "legacy_field": "stock",
                    "conversion": "direct"  # stock -> available_qty
                }
            },
            "quantity": {
                "type": "integer",
                "required": True,
                "description": "Requested quantity for order",
                "min_value": 1
            },
            "order_id": {
                "type": "string",
                "required": False,
                "description": "Unique order identifier"
            }
        },
        "endpoints": {
            "inventory": {
                "method": "GET",
                "path": "/inventory/{item_id}",
                "returns": ["item_id", "available_qty"]
            },
            "create_order": {
                "method": "POST",
                "path": "/order",
                "requires": ["item_id", "quantity"],
                "returns": ["order_id", "item_id", "quantity", "status", "message"]
            }
        },
        "validation_rules": {
            "available_qty_check": {
                "description": "Ensure requested quantity does not exceed available_qty",
                "condition": "quantity <= available_qty",
                "error_message": "Insufficient available quantity"
            }
        }
    }
    
    # If data_source is provided, analyze it for additional field information
    if data_source:
        definitions = _analyze_data_source(data_source, definitions)
    
    return definitions


def _analyze_data_source(data_source, definitions):
    """
    Analyze data source to extract field information.
    
    Args:
        data_source (dict): Source data to analyze
        definitions (dict): Current definitions to update
    
    Returns:
        dict: Updated definitions
    """
    if not isinstance(data_source, dict):
        return definitions
    
    # Check for stock field (legacy) and map to available_qty
    if 'stock' in data_source:
        definitions["fields"]["available_qty"]["legacy_value"] = data_source['stock']
        definitions["fields"]["available_qty"]["note"] = f"Legacy stock value: {data_source['stock']}"
    
    # Check for available_qty field
    if 'available_qty' in data_source:
        definitions["fields"]["available_qty"]["current_value"] = data_source['available_qty']
    
    # Add any additional fields from data_source
    for field, value in data_source.items():
        if field not in definitions["fields"]:
            definitions["fields"][field] = {
                "type": type(value).__name__,
                "value": value,
                "description": f"Additional field from data source"
            }
    
    return definitions


def map_stock_to_available_qty(data):
    """
    Convert stock field to available_qty in data.
    
    Args:
        data (dict): Data containing stock field
    
    Returns:
        dict: Data with available_qty field (stock removed or renamed)
    """
    if not isinstance(data, dict):
        return data
    
    result = data.copy()
    
    # If stock exists, rename to available_qty
    if 'stock' in result:
        result['available_qty'] = result.pop('stock')
    
    return result


def validate_order_data(order_data, inventory_data):
    """
    Validate order data against inventory using available_qty.
    
    Args:
        order_data (dict): Order request data
        inventory_data (dict): Inventory data with available_qty
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if not order_data or not inventory_data:
        return False, "Missing order or inventory data"
    
    required_fields = ['item_id', 'quantity']
    for field in required_fields:
        if field not in order_data:
            return False, f"Missing required field: {field}"
    
    if 'available_qty' not in inventory_data:
        return False, "Inventory data missing available_qty field"
    
    try:
        quantity = int(order_data['quantity'])
        available_qty = int(inventory_data['available_qty'])
        
        if quantity <= 0:
            return False, "Quantity must be greater than 0"
        
        if quantity > available_qty:
            return False, f"Insufficient available quantity. Requested: {quantity}, Available: {available_qty}"
        
        return True, "Validation passed"
    
    except (ValueError, TypeError):
        return False, "Invalid quantity or available_qty values"


if __name__ == "__main__":
    # Test the functions
    test_data = {"item_id": "TEST123", "stock": 15}
    definitions = get_definitions(test_data)
    
    print("Field Definitions:")
    for field, info in definitions["fields"].items():
        print(f"  {field}: {info.get('description', 'No description')}")
    
    print("\nMapped data:")
    mapped = map_stock_to_available_qty(test_data)
    print(f"  Original: {test_data}")
    print(f"  Mapped: {mapped}")
    
    print("\nValidation test:")
    order = {"item_id": "TEST123", "quantity": 5}
    inventory = {"item_id": "TEST123", "available_qty": 10}
    valid, message = validate_order_data(order, inventory)
    print(f"  Valid: {valid}, Message: {message}")
