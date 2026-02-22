"""
Test Runner
Main entry point to execute all integration tests
"""

from integration_tests import IntegrationTestSuite
from report_generator import ReportGenerator


def main():
    """Run all integration tests and generate reports"""
    
    # Initialize test suite
    test_suite = IntegrationTestSuite()
    
    # Run all tests
    test_suite.run_all_tests()
    
    # Get summary
    summary = test_suite.get_summary()
    
    # Generate reports
    report_gen = ReportGenerator(summary)
    report_gen.generate_console_report()
    report_gen.generate_html_report("test_report.html")
    
    print("\n✅ Integration testing completed!")
    print("📊 Check test_report.html for detailed results")
    
    # Return exit code based on test results
    return 0 if summary['failed'] == 0 else 1


if __name__ == "__main__":
    exit(main())
