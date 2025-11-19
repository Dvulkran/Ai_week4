"""
AI-Enhanced Automated Login Testing with Selenium
Demonstrates AI-powered element detection and intelligent test execution
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
from datetime import datetime

class AIEnhancedLoginTest:
    """
    AI-enhanced login test automation
    Features:
    - Smart element detection with multiple fallback strategies
    - Self-healing selectors
    - Detailed result tracking
    """
    
    def __init__(self, base_url):
        self.base_url = base_url
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)
        self.results = {
            'total_tests': 0,
            'passed': 0,
            'failed': 0,
            'test_details': []
        }
    
    def smart_find_element(self, identifiers):
        """
        AI-inspired element detection with multiple strategies
        Tries multiple selectors until one works (self-healing)
        """
        for identifier_type, identifier_value in identifiers:
            try:
                if identifier_type == 'id':
                    return self.driver.find_element(By.ID, identifier_value)
                elif identifier_type == 'name':
                    return self.driver.find_element(By.NAME, identifier_value)
                elif identifier_type == 'xpath':
                    return self.driver.find_element(By.XPATH, identifier_value)
                elif identifier_type == 'css':
                    return self.driver.find_element(By.CSS_SELECTOR, identifier_value)
                elif identifier_type == 'text':
                    return self.driver.find_element(By.LINK_TEXT, identifier_value)
            except NoSuchElementException:
                continue
        raise NoSuchElementException(f"Could not find element with any identifier")
    
    def log_result(self, test_name, status, message, duration):
        """Log test results for reporting"""
        self.results['total_tests'] += 1
        if status == 'PASS':
            self.results['passed'] += 1
        else:
            self.results['failed'] += 1
        
        self.results['test_details'].append({
            'test': test_name,
            'status': status,
            'message': message,
            'duration': f"{duration:.2f}s",
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    
    def test_valid_login(self):
        """Test Case 1: Valid credentials should succeed"""
        test_name = "Valid Login Test"
        start_time = time.time()
        
        try:
            self.driver.get(f"{self.base_url}/login")
            
            # Smart element detection - tries multiple selectors
            username_field = self.smart_find_element([
                ('id', 'username'),
                ('name', 'username'),
                ('xpath', "//input[@type='text' or @type='email']"),
                ('css', 'input[placeholder*="username" i]')
            ])
            username_field.clear()
            username_field.send_keys('valid_user@example.com')
            
            password_field = self.smart_find_element([
                ('id', 'password'),
                ('name', 'password'),
                ('xpath', "//input[@type='password']"),
                ('css', 'input[type="password"]')
            ])
            password_field.clear()
            password_field.send_keys('SecurePass123')
            
            login_button = self.smart_find_element([
                ('id', 'login-button'),
                ('xpath', "//button[contains(text(), 'Login') or contains(text(), 'Sign in')]"),
                ('css', 'button[type="submit"]')
            ])
            login_button.click()
            
            # Wait for dashboard or success indicator
            self.wait.until(
                EC.url_contains('/dashboard') or 
                EC.presence_of_element_located((By.CLASS_NAME, 'dashboard'))
            )
            
            duration = time.time() - start_time
            self.log_result(test_name, 'PASS', 'Successfully logged in', duration)
            return True
            
        except Exception as e:
            duration = time.time() - start_time
            self.log_result(test_name, 'FAIL', str(e), duration)
            return False
    
    def test_invalid_username(self):
        """Test Case 2: Invalid username should show error"""
        test_name = "Invalid Username Test"
        start_time = time.time()
        
        try:
            self.driver.get(f"{self.base_url}/login")
            
            username_field = self.smart_find_element([
                ('id', 'username'),
                ('name', 'username'),
                ('xpath', "//input[@type='text' or @type='email']")
            ])
            username_field.send_keys('invalid_user@example.com')
            
            password_field = self.smart_find_element([
                ('id', 'password'),
                ('name', 'password'),
                ('xpath', "//input[@type='password']")
            ])
            password_field.send_keys('SomePassword123')
            
            login_button = self.smart_find_element([
                ('id', 'login-button'),
                ('xpath', "//button[contains(text(), 'Login')]")
            ])
            login_button.click()
            
            # Wait for error message
            error_element = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '.error, .alert-danger, [role="alert"]'))
            )
            
            if 'invalid' in error_element.text.lower() or 'incorrect' in error_element.text.lower():
                duration = time.time() - start_time
                self.log_result(test_name, 'PASS', 'Error message displayed correctly', duration)
                return True
            else:
                raise Exception('Expected error message not found')
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_result(test_name, 'FAIL', str(e), duration)
            return False
    
    def test_invalid_password(self):
        """Test Case 3: Invalid password should show error"""
        test_name = "Invalid Password Test"
        start_time = time.time()
        
        try:
            self.driver.get(f"{self.base_url}/login")
            
            username_field = self.smart_find_element([
                ('id', 'username'),
                ('name', 'username')
            ])
            username_field.send_keys('valid_user@example.com')
            
            password_field = self.smart_find_element([
                ('id', 'password'),
                ('name', 'password')
            ])
            password_field.send_keys('WrongPassword')
            
            login_button = self.smart_find_element([
                ('id', 'login-button'),
                ('xpath', "//button[contains(text(), 'Login')]")
            ])
            login_button.click()
            
            error_element = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '.error, .alert-danger'))
            )
            
            duration = time.time() - start_time
            self.log_result(test_name, 'PASS', 'Error message displayed for wrong password', duration)
            return True
            
        except Exception as e:
            duration = time.time() - start_time
            self.log_result(test_name, 'FAIL', str(e), duration)
            return False
    
    def test_empty_fields(self):
        """Test Case 4: Empty fields should prevent login"""
        test_name = "Empty Fields Test"
        start_time = time.time()
        
        try:
            self.driver.get(f"{self.base_url}/login")
            
            login_button = self.smart_find_element([
                ('id', 'login-button'),
                ('xpath', "//button[contains(text(), 'Login')]")
            ])
            login_button.click()
            
            # Check for validation error or that URL hasn't changed
            time.sleep(1)  # Brief pause for validation
            
            if '/login' in self.driver.current_url:
                duration = time.time() - start_time
                self.log_result(test_name, 'PASS', 'Login prevented with empty fields', duration)
                return True
            else:
                raise Exception('Login should not proceed with empty fields')
                
        except Exception as e:
            duration = time.time() - start_time
            self.log_result(test_name, 'FAIL', str(e), duration)
            return False
    
    def generate_report(self):
        """Generate test execution report"""
        print("\n" + "="*60)
        print("AI-ENHANCED LOGIN TEST RESULTS")
        print("="*60)
        print(f"Total Tests: {self.results['total_tests']}")
        print(f"Passed: {self.results['passed']} ✓")
        print(f"Failed: {self.results['failed']} ✗")
        print(f"Success Rate: {(self.results['passed']/self.results['total_tests']*100):.1f}%")
        print("="*60)
        print("\nDetailed Results:")
        print("-"*60)
        
        for test in self.results['test_details']:
            status_symbol = "✓" if test['status'] == 'PASS' else "✗"
            print(f"\n{status_symbol} {test['test']}")
            print(f"  Status: {test['status']}")
            print(f"  Duration: {test['duration']}")
            print(f"  Message: {test['message']}")
            print(f"  Time: {test['timestamp']}")
        
        print("\n" + "="*60)
    
    def run_all_tests(self):
        """Execute all test cases"""
        print("Starting AI-Enhanced Login Test Suite...\n")
        
        self.test_valid_login()
        self.test_invalid_username()
        self.test_invalid_password()
        self.test_empty_fields()
        
        self.generate_report()
    
    def cleanup(self):
        """Close browser and cleanup"""
        self.driver.quit()


# Example Usage
if __name__ == "__main__":
    # Replace with your actual login page URL
    test_suite = AIEnhancedLoginTest("https://example.com")
    
    try:
        test_suite.run_all_tests()
    finally:
        test_suite.cleanup()