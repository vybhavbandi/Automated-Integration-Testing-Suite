"""
Report Generator
Generates test reports in console and HTML format
"""

from datetime import datetime


class ReportGenerator:
    def __init__(self, test_summary):
        self.summary = test_summary
    
    def generate_console_report(self):
        """Generate console report"""
        print("\n" + "=" * 60)
        print("INTEGRATION TEST REPORT")
        print("=" * 60)
        print(f"Total Tests: {self.summary['total']}")
        print(f"Passed: {self.summary['passed']} ✓")
        print(f"Failed: {self.summary['failed']} ✗")
        print(f"Success Rate: {(self.summary['passed']/self.summary['total']*100):.1f}%")
        print("=" * 60)
        
        print("\nDETAILED RESULTS:")
        print("-" * 60)
        for result in self.summary['results']:
            status_symbol = "✓" if result['status'] == 'PASSED' else "✗"
            print(f"{status_symbol} {result['test']}: {result['status']}")
            if result['message']:
                print(f"  → {result['message']}")
        print("-" * 60)
    
    def generate_html_report(self, filename="test_report.html"):
        """Generate HTML report"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Integration Test Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f5f5f5;
        }}
        .container {{
            background-color: white;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            border-bottom: 3px solid #4CAF50;
            padding-bottom: 10px;
        }}
        .summary {{
            display: flex;
            gap: 20px;
            margin: 20px 0;
        }}
        .stat-box {{
            padding: 20px;
            border-radius: 5px;
            flex: 1;
            text-align: center;
        }}
        .total {{ background-color: #2196F3; color: white; }}
        .passed {{ background-color: #4CAF50; color: white; }}
        .failed {{ background-color: #f44336; color: white; }}
        .stat-number {{
            font-size: 36px;
            font-weight: bold;
        }}
        .stat-label {{
            font-size: 14px;
            margin-top: 5px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #4CAF50;
            color: white;
        }}
        .status-passed {{
            color: #4CAF50;
            font-weight: bold;
        }}
        .status-failed {{
            color: #f44336;
            font-weight: bold;
        }}
        .timestamp {{
            color: #666;
            font-size: 12px;
            margin-top: 20px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Integration Testing Suite - Test Report</h1>
        
        <div class="summary">
            <div class="stat-box total">
                <div class="stat-number">{self.summary['total']}</div>
                <div class="stat-label">Total Tests</div>
            </div>
            <div class="stat-box passed">
                <div class="stat-number">{self.summary['passed']}</div>
                <div class="stat-label">Passed</div>
            </div>
            <div class="stat-box failed">
                <div class="stat-number">{self.summary['failed']}</div>
                <div class="stat-label">Failed</div>
            </div>
        </div>
        
        <h2>Test Results</h2>
        <table>
            <tr>
                <th>Test Name</th>
                <th>Status</th>
                <th>Message</th>
            </tr>
"""
        
        for result in self.summary['results']:
            status_class = "status-passed" if result['status'] == 'PASSED' else "status-failed"
            message = result['message'] if result['message'] else "-"
            html_content += f"""
            <tr>
                <td>{result['test']}</td>
                <td class="{status_class}">{result['status']}</td>
                <td>{message}</td>
            </tr>
"""
        
        html_content += f"""
        </table>
        
        <div class="timestamp">
            Report generated on: {timestamp}
        </div>
    </div>
</body>
</html>
"""
        
        with open(filename, 'w') as f:
            f.write(html_content)
        
        print(f"\n📄 HTML report generated: {filename}")
