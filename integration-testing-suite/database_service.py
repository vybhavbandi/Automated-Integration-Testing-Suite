"""
Database Service Module
Simulates database operations with availability control
"""

class DatabaseService:
    def __init__(self):
        self.data = {}
        self.is_available = True
    
    def set_availability(self, available):
        """Simulate database availability"""
        self.is_available = available
        status = "available" if available else "unavailable"
        print(f"[DATABASE SERVICE] Database is now {status}")
    
    def store_data(self, key, value):
        """Store data in database"""
        if not self.is_available:
            print(f"[DATABASE SERVICE] Failed to store - Database unavailable")
            return {
                'success': False,
                'error': 'Database unavailable'
            }
        
        self.data[key] = value
        print(f"[DATABASE SERVICE] Stored data with key: {key}")
        return {
            'success': True,
            'key': key
        }
    
    def retrieve_data(self, key):
        """Retrieve data from database"""
        if not self.is_available:
            print(f"[DATABASE SERVICE] Failed to retrieve - Database unavailable")
            return None
        
        if key in self.data:
            print(f"[DATABASE SERVICE] Retrieved data for key: {key}")
            return self.data[key]
        else:
            print(f"[DATABASE SERVICE] Key not found: {key}")
            return None
    
    def clear_data(self):
        """Clear all data"""
        self.data = {}
        print(f"[DATABASE SERVICE] Database cleared")
