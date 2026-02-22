"""
Payment Service Module
Processes payments with user validation
"""

class PaymentService:
    def __init__(self, user_service):
        self.user_service = user_service
        self.transactions = []
    
    def process_payment(self, user_id, amount):
        """Process payment for a user"""
        print(f"[PAYMENT SERVICE] Processing payment of ${amount} for user {user_id}")
        
        # Validate user exists
        user = self.user_service.get_user(user_id)
        if not user:
            print(f"[PAYMENT SERVICE] Payment failed - User {user_id} does not exist")
            return {
                'success': False,
                'error': 'User not found',
                'user_id': user_id
            }
        
        # Process payment
        transaction = {
            'user_id': user_id,
            'amount': amount,
            'status': 'completed',
            'user_name': user['name']
        }
        self.transactions.append(transaction)
        print(f"[PAYMENT SERVICE] Payment successful for {user['name']}")
        
        return {
            'success': True,
            'transaction': transaction
        }
    
    def get_transactions(self):
        """Get all transactions"""
        return self.transactions
