def some_helper_function(param1, param2):
    # This is a placeholder for a helper function that performs a specific task.
    return param1 + param2

def another_helper_function(data):
    # This function processes the data in some way.
    processed_data = [d * 2 for d in data]
    return processed_data

def format_response(data):
    # This function formats the response data for API output.
    return {
        "status": "success",
        "data": data
    }

def log_error(error_message):
    # This function logs error messages.
    print(f"Error: {error_message}")  # Replace with a proper logging mechanism.