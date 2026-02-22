"""
Integration Testing Suite
Tests interaction between User, Payment, and Database services
"""

from user_service import UserService
from payment_service import PaymentService
from database_service import DatabaseService


class IntegrationTestSuite:
    def __init__(self):
        self.test_results = []
        self.passed = 0
        self.failed = 0
    
    def setup(self):
        """Initialize all services"""
        self.user_service = UserService()
        self.payment_service = PaymentService(self.user_service)
        self.database_service = DatabaseService()
    
    def teardown(self):
        """Clean up after tests"""
        self.database_service.clear_data()
    
    def log_test(self, test_name, passed, message=""):
        """Log test result"""
        result = {
            'test': test_name,
            'status': 'PASSED' if passed else 'FAILED',
            'message': message
        }
        self.test_results.append(result)
        
        if passed:
            self.passed += 1
            print(f"✓ {test_name} - PASSED")
        else:
            self.failed += 1
            print(f"✗ {test_name} - FAILED: {message}")
    
    def test_user_creation(self):
        """Test 1: User creation"""
        print("\n--- Test 1: User Creation ---")
        user = self.user_service.create_user("Alice", "alice@example.com")
        
        if user and user['name'] == "Alice":
            self.log_test("User Creation", True)
        else:
            self.log_test("User Creation", False, "User not created properly")
    
    def test_user_payment_integration(self):
        """Test 2: User creation → Payment processing"""
        print("\n--- Test 2: User-Payment Integration ---")
        user = self.user_service.create_user("Bob", "bob@example.com")
        result = self.payment_service.process_payment(user['id'], 100.0)
        
        if result['success']:
            self.log_test("User-Payment Integration", True)
        else:
            self.log_test("User-Payment Integration", False, result.get('error', 'Unknown error'))
    
    def test_payment_with_invalid_user(self):
        """Test 3: Payment failure - User not found"""
        print("\n--- Test 3: Payment with Invalid User ---")
        result = self.payment_service.process_payment(9999, 50.0)
        
        if not result['success'] and result['error'] == 'User not found':
            self.log_test("Payment Failure Detection", True)
        else:
            self.log_test("Payment Failure Detection", False, "Should fail for invalid user")
    
    def test_full_integration_flow(self):
        """Test 4: User → Payment → Database (Full flow)"""
        print("\n--- Test 4: Full Integration Flow ---")
        
        # Create user
        user = self.user_service.create_user("Charlie", "charlie@example.com")
        
        # Process payment
        payment_result = self.payment_service.process_payment(user['id'], 200.0)
        
        # Store in database
        db_result = self.database_service.store_data(
            f"payment_{user['id']}", 
            payment_result['transaction']
        )
        
        # Retrieve from database
        stored_data = self.database_service.retrieve_data(f"payment_{user['id']}")
        
        if payment_result['success'] and db_result['success'] and stored_data:
            self.log_test("Full Integration Flow", True)
        else:
            self.log_test("Full Integration Flow", False, "Data flow interrupted")
    
    def test_database_unavailable(self):
        """Test 5: Database unavailability handling"""
        print("\n--- Test 5: Database Unavailability ---")
        
        self.database_service.set_availability(False)
        result = self.database_service.store_data("test_key", "test_value")
        self.database_service.set_availability(True)
        
        if not result['success'] and result['error'] == 'Database unavailable':
            self.log_test("Database Failure Detection", True)
        else:
            self.log_test("Database Failure Detection", False, "Should detect database failure")
    
    def test_data_flow_validation(self):
        """Test 6: Data consistency across modules"""
        print("\n--- Test 6: Data Flow Validation ---")
        
        user = self.user_service.create_user("Diana", "diana@example.com")
        payment_result = self.payment_service.process_payment(user['id'], 150.0)
        
        # Validate data consistency
        transaction = payment_result['transaction']
        retrieved_user = self.user_service.get_user(user['id'])
        
        if (transaction['user_id'] == user['id'] and 
            transaction['user_name'] == retrieved_user['name']):
            self.log_test("Data Flow Validation", True)
        else:
            self.log_test("Data Flow Validation", False, "Data mismatch detected")
    
    def test_module_communication(self):
        """Test 7: Module communication validation"""
        print("\n--- Test 7: Module Communication ---")
        
        user = self.user_service.create_user("Eve", "eve@example.com")
        
        # Test if payment service can communicate with user service
        user_exists = self.user_service.user_exists(user['id'])
        payment_result = self.payment_service.process_payment(user['id'], 75.0)
        
        if user_exists and payment_result['success']:
            self.log_test("Module Communication", True)
        else:
            self.log_test("Module Communication", False, "Communication failure")
    
    def run_all_tests(self):
        """Execute all integration tests"""
        print("=" * 60)
        print("INTEGRATION TESTING SUITE - STARTING")
        print("=" * 60)
        
        self.setup()
        
        # Run all tests
        self.test_user_creation()
        self.test_user_payment_integration()
        self.test_payment_with_invalid_user()
        self.test_full_integration_flow()
        self.test_database_unavailable()
        self.test_data_flow_validation()
        self.test_module_communication()
        
        self.teardown()
        
        return self.test_results
    
    def get_summary(self):
        """Get test summary"""
        return {
            'total': len(self.test_results),
            'passed': self.passed,
            'failed': self.failed,
            'results': self.test_results
        }
