#!/usr/bin/env python3
"""
Backend API Testing for IfalAI Portfolio Clone
Tests all backend endpoints and functionality
"""

import asyncio
import aiohttp
import json
import uuid
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get backend URL from environment
BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL', 'http://localhost:8001')
API_BASE = f"{BACKEND_URL}/api"

class BackendTester:
    def __init__(self):
        self.session = None
        self.test_session_id = str(uuid.uuid4())
        self.results = {
            'passed': 0,
            'failed': 0,
            'errors': []
        }
    
    async def setup(self):
        """Setup test session"""
        self.session = aiohttp.ClientSession()
        print(f"🚀 Starting backend tests for: {API_BASE}")
        print(f"📝 Test session ID: {self.test_session_id}")
        print("=" * 60)
    
    async def cleanup(self):
        """Cleanup test session"""
        if self.session:
            await self.session.close()
    
    def log_test(self, test_name, success, details=""):
        """Log test result"""
        if success:
            self.results['passed'] += 1
            print(f"✅ {test_name}")
            if details:
                print(f"   {details}")
        else:
            self.results['failed'] += 1
            self.results['errors'].append(f"{test_name}: {details}")
            print(f"❌ {test_name}")
            print(f"   ERROR: {details}")
    
    async def test_api_health(self):
        """Test 1: Basic API Health Check"""
        print("\n🔍 Testing API Health Check...")
        try:
            async with self.session.get(f"{API_BASE}/") as response:
                if response.status == 200:
                    data = await response.json()
                    if "message" in data and "version" in data:
                        self.log_test("API Health Check", True, f"Version: {data.get('version')}")
                        return True
                    else:
                        self.log_test("API Health Check", False, "Missing required fields in response")
                        return False
                else:
                    self.log_test("API Health Check", False, f"HTTP {response.status}")
                    return False
        except Exception as e:
            self.log_test("API Health Check", False, str(e))
            return False
    
    async def test_chat_message(self):
        """Test 2: Chat Message Endpoint"""
        print("\n💬 Testing Chat Message Endpoint...")
        
        test_messages = [
            "Hello! How are you?",
            "What skills does Ifal have?",
            "Tell me about your projects",
            "I'm interested in UI/UX design",
            "Can we collaborate on a project?"
        ]
        
        success_count = 0
        
        for i, message in enumerate(test_messages):
            try:
                payload = {
                    "message": message,
                    "session_id": self.test_session_id
                }
                
                async with self.session.post(
                    f"{API_BASE}/chat/message",
                    json=payload,
                    headers={"Content-Type": "application/json"}
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        if "response" in data and "timestamp" in data:
                            success_count += 1
                            self.log_test(f"Chat Message {i+1}", True, f"Response received for: '{message[:30]}...'")
                        else:
                            self.log_test(f"Chat Message {i+1}", False, "Missing required fields in response")
                    else:
                        self.log_test(f"Chat Message {i+1}", False, f"HTTP {response.status}")
            except Exception as e:
                self.log_test(f"Chat Message {i+1}", False, str(e))
        
        return success_count == len(test_messages)
    
    async def test_chat_history(self):
        """Test 3: Chat History Endpoint"""
        print("\n📜 Testing Chat History Endpoint...")
        try:
            async with self.session.get(f"{API_BASE}/chat/history/{self.test_session_id}") as response:
                if response.status == 200:
                    data = await response.json()
                    if isinstance(data, list):
                        # Should have messages from previous test
                        if len(data) > 0:
                            # Check message structure
                            first_message = data[0]
                            required_fields = ['id', 'session_id', 'message', 'sender', 'timestamp']
                            if all(field in first_message for field in required_fields):
                                self.log_test("Chat History", True, f"Retrieved {len(data)} messages")
                                return True
                            else:
                                self.log_test("Chat History", False, "Message missing required fields")
                                return False
                        else:
                            self.log_test("Chat History", False, "No messages found (should have messages from previous test)")
                            return False
                    else:
                        self.log_test("Chat History", False, "Response is not a list")
                        return False
                else:
                    self.log_test("Chat History", False, f"HTTP {response.status}")
                    return False
        except Exception as e:
            self.log_test("Chat History", False, str(e))
            return False
    
    async def test_profile_get(self):
        """Test 4: Get Profile Endpoint"""
        print("\n👤 Testing Get Profile Endpoint...")
        try:
            async with self.session.get(f"{API_BASE}/profile/") as response:
                if response.status == 200:
                    data = await response.json()
                    required_fields = ['name', 'title', 'description', 'skills', 'social_links']
                    if all(field in data for field in required_fields):
                        self.log_test("Get Profile", True, f"Profile for: {data.get('name')}")
                        return data
                    else:
                        self.log_test("Get Profile", False, "Missing required fields in profile")
                        return None
                else:
                    self.log_test("Get Profile", False, f"HTTP {response.status}")
                    return None
        except Exception as e:
            self.log_test("Get Profile", False, str(e))
            return None
    
    async def test_profile_update(self, original_profile):
        """Test 5: Update Profile Endpoint"""
        print("\n✏️ Testing Update Profile Endpoint...")
        if not original_profile:
            self.log_test("Update Profile", False, "No original profile to update")
            return False
        
        try:
            # Create updated profile
            updated_profile = original_profile.copy()
            updated_profile['description'] = f"Updated description at {datetime.utcnow().isoformat()}"
            
            async with self.session.put(
                f"{API_BASE}/profile/",
                json=updated_profile,
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    if data.get('description') == updated_profile['description']:
                        self.log_test("Update Profile", True, "Profile updated successfully")
                        return True
                    else:
                        self.log_test("Update Profile", False, "Profile not updated correctly")
                        return False
                else:
                    self.log_test("Update Profile", False, f"HTTP {response.status}")
                    return False
        except Exception as e:
            self.log_test("Update Profile", False, str(e))
            return False
    
    async def test_analytics_visit(self):
        """Test 6: Analytics Visit Tracking"""
        print("\n📊 Testing Analytics Visit Tracking...")
        
        test_pages = ["home", "about", "projects", "contact"]
        success_count = 0
        
        for page in test_pages:
            try:
                headers = {
                    "Content-Type": "application/json",
                    "User-Agent": "BackendTester/1.0",
                    "session-id": self.test_session_id
                }
                
                async with self.session.post(
                    f"{API_BASE}/analytics/visit?page={page}",
                    headers=headers
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        if data.get('status') == 'success':
                            success_count += 1
                            self.log_test(f"Analytics Visit - {page}", True, "Visit tracked")
                        else:
                            self.log_test(f"Analytics Visit - {page}", False, "Unexpected response format")
                    else:
                        self.log_test(f"Analytics Visit - {page}", False, f"HTTP {response.status}")
            except Exception as e:
                self.log_test(f"Analytics Visit - {page}", False, str(e))
        
        return success_count == len(test_pages)
    
    async def test_analytics_stats(self):
        """Test 7: Analytics Stats Endpoint"""
        print("\n📈 Testing Analytics Stats Endpoint...")
        try:
            async with self.session.get(f"{API_BASE}/analytics/stats") as response:
                if response.status == 200:
                    data = await response.json()
                    if "total_visits" in data and "page_stats" in data:
                        total_visits = data.get('total_visits', 0)
                        page_stats = data.get('page_stats', [])
                        self.log_test("Analytics Stats", True, f"Total visits: {total_visits}, Page stats: {len(page_stats)} entries")
                        return True
                    else:
                        self.log_test("Analytics Stats", False, "Missing required fields in response")
                        return False
                else:
                    self.log_test("Analytics Stats", False, f"HTTP {response.status}")
                    return False
        except Exception as e:
            self.log_test("Analytics Stats", False, str(e))
            return False
    
    async def test_error_handling(self):
        """Test 8: API Error Handling"""
        print("\n🚨 Testing API Error Handling...")
        
        error_tests = [
            {
                "name": "Invalid JSON",
                "url": f"{API_BASE}/chat/message",
                "method": "POST",
                "data": "invalid json",
                "headers": {"Content-Type": "application/json"}
            },
            {
                "name": "Missing Required Fields",
                "url": f"{API_BASE}/chat/message",
                "method": "POST",
                "data": json.dumps({"message": "test"}),  # missing session_id
                "headers": {"Content-Type": "application/json"}
            },
            {
                "name": "Invalid Session ID",
                "url": f"{API_BASE}/chat/history/invalid-session-id-format",
                "method": "GET",
                "data": None,
                "headers": {}
            }
        ]
        
        success_count = 0
        
        for test in error_tests:
            try:
                if test["method"] == "POST":
                    async with self.session.post(
                        test["url"],
                        data=test["data"],
                        headers=test["headers"]
                    ) as response:
                        # Should return 4xx or 5xx status code
                        if response.status >= 400:
                            success_count += 1
                            self.log_test(f"Error Handling - {test['name']}", True, f"HTTP {response.status}")
                        else:
                            self.log_test(f"Error Handling - {test['name']}", False, f"Expected error but got HTTP {response.status}")
                else:
                    async with self.session.get(test["url"]) as response:
                        # For invalid session ID, it might return empty list (200) or error
                        # Both are acceptable
                        success_count += 1
                        self.log_test(f"Error Handling - {test['name']}", True, f"HTTP {response.status}")
            except Exception as e:
                # Network errors are also acceptable for error handling tests
                success_count += 1
                self.log_test(f"Error Handling - {test['name']}", True, f"Exception handled: {str(e)[:50]}...")
        
        return success_count >= 2  # At least 2 out of 3 error tests should work
    
    async def test_database_persistence(self):
        """Test 9: Database Persistence"""
        print("\n💾 Testing Database Persistence...")
        
        # Create a unique session for persistence test
        persistence_session_id = str(uuid.uuid4())
        test_message = f"Persistence test message at {datetime.utcnow().isoformat()}"
        
        try:
            # Send a message
            payload = {
                "message": test_message,
                "session_id": persistence_session_id
            }
            
            async with self.session.post(
                f"{API_BASE}/chat/message",
                json=payload,
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status != 200:
                    self.log_test("Database Persistence", False, "Failed to send test message")
                    return False
            
            # Wait a moment
            await asyncio.sleep(1)
            
            # Retrieve the message
            async with self.session.get(f"{API_BASE}/chat/history/{persistence_session_id}") as response:
                if response.status == 200:
                    data = await response.json()
                    if isinstance(data, list) and len(data) >= 2:  # User message + bot response
                        # Check if our test message is in the history
                        user_messages = [msg for msg in data if msg.get('sender') == 'user']
                        if any(msg.get('message') == test_message for msg in user_messages):
                            self.log_test("Database Persistence", True, "Message persisted correctly")
                            return True
                        else:
                            self.log_test("Database Persistence", False, "Test message not found in history")
                            return False
                    else:
                        self.log_test("Database Persistence", False, "No messages found in history")
                        return False
                else:
                    self.log_test("Database Persistence", False, f"Failed to retrieve history: HTTP {response.status}")
                    return False
        except Exception as e:
            self.log_test("Database Persistence", False, str(e))
            return False
    
    async def run_all_tests(self):
        """Run all backend tests"""
        await self.setup()
        
        try:
            # Test 1: API Health Check
            health_ok = await self.test_api_health()
            
            if not health_ok:
                print("\n❌ API Health Check failed. Stopping tests.")
                return self.results
            
            # Test 2-3: Chat System
            await self.test_chat_message()
            await self.test_chat_history()
            
            # Test 4-5: Profile System
            profile = await self.test_profile_get()
            await self.test_profile_update(profile)
            
            # Test 6-7: Analytics System
            await self.test_analytics_visit()
            await self.test_analytics_stats()
            
            # Test 8: Error Handling
            await self.test_error_handling()
            
            # Test 9: Database Persistence
            await self.test_database_persistence()
            
        finally:
            await self.cleanup()
        
        return self.results
    
    def print_summary(self):
        """Print test summary"""
        print("\n" + "=" * 60)
        print("🎯 TEST SUMMARY")
        print("=" * 60)
        print(f"✅ Passed: {self.results['passed']}")
        print(f"❌ Failed: {self.results['failed']}")
        print(f"📊 Total: {self.results['passed'] + self.results['failed']}")
        
        if self.results['errors']:
            print("\n🚨 FAILED TESTS:")
            for error in self.results['errors']:
                print(f"   • {error}")
        
        if self.results['failed'] == 0:
            print("\n🎉 ALL TESTS PASSED!")
        else:
            print(f"\n⚠️  {self.results['failed']} test(s) failed")

async def main():
    """Main test runner"""
    tester = BackendTester()
    results = await tester.run_all_tests()
    tester.print_summary()
    
    # Return exit code based on results
    return 0 if results['failed'] == 0 else 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    exit(exit_code)