class DataValidator:
    def __init__(self):
        pass

    def validate_data(self, data):
        if not isinstance(data, dict):
            raise ValueError("Data must be a dictionary.")
        
        # Add more validation rules as needed
        return True

    def validate_date(self, date_str):
        from datetime import datetime
        
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")
        
        return True

    def validate_status(self, status):
        valid_statuses = ['success', 'failure', 'pending']
        if status not in valid_statuses:
            raise ValueError(f"Status must be one of {valid_statuses}.")
        
        return True