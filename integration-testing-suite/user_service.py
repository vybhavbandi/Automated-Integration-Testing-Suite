"""
User Service Module
Handles user creation and retrieval operations
"""

class UserService:
    def __init__(self):
        self.users = {}
        self.user_id_counter = 1
    
    def create_user(self, name, email):
        """Create a new user and return user object"""
        user_id = self.user_id_counter
        user = {
            'id': user_id,
            'name': name,
            'email': email,
            'status': 'active'
        }
        self.users[user_id] = user
        self.user_id_counter += 1
        print(f"[USER SERVICE] Created user: {name} (ID: {user_id})")
        return user
    
    def get_user(self, user_id):
        """Fetch user data by ID"""
        if user_id in self.users:
            print(f"[USER SERVICE] Retrieved user ID: {user_id}")
            return self.users[user_id]
        else:
            print(f"[USER SERVICE] User not found: {user_id}")
            return None
    
    def user_exists(self, user_id):
        """Check if user exists"""
        return user_id in self.users
