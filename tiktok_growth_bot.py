#!/usr/bin/env python3
"""
TikTok Growth Bot - Complete Automation Script
Author: AI Assistant
Description: Comprehensive TikTok growth automation with multiple strategies
"""

import time
import random
import requests
import schedule
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class TikTokSafetyMeasures:
    """Safety measures to avoid detection"""
    
    @staticmethod
    def human_like_delay(min_seconds: float = 2, max_seconds: float = 8) -> None:
        """Add random delays to mimic human behavior"""
        delay = random.uniform(min_seconds, max_seconds)
        time.sleep(delay)
        return delay

    @staticmethod
    def randomize_actions(actions: list) -> list:
        """Randomize the order of actions"""
        random.shuffle(actions)
        return actions

    @staticmethod
    def get_random_user_agent() -> str:
        """Get random user agent"""
        user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1'
        ]
        return random.choice(user_agents)

    @staticmethod
    def should_take_break() -> bool:
        """Decide if we should take a longer break"""
        return random.random() < 0.2  # 20% chance to take a break

    @staticmethod
    def take_break(min_minutes: int = 5, max_minutes: int = 15) -> None:
        """Take a longer break between sessions"""
        break_time = random.randint(min_minutes, max_minutes)
        print(f"🔄 Taking a break for {break_time} minutes...")
        time.sleep(break_time * 60)

class TikTokAPIClient:
    """TikTok API client for direct API calls"""
    
    def __init__(self, session_id: str = None):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': TikTokSafetyMeasures.get_random_user_agent(),
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'en-US,en;q=0.5',
            'Content-Type': 'application/json',
        }
        
        if session_id:
            self.headers['Cookie'] = f'sessionid={session_id}'

    def follow_user(self, user_id: str) -> Dict:
        """Follow a specific user via API"""
        url = f"https://www.tiktok.com/api/user/follow/{user_id}/"
        try:
            response = self.session.post(url, headers=self.headers)
            return {
                'success': response.status_code == 200,
                'status_code': response.status_code,
                'data': response.json() if response.status_code == 200 else None
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def like_video(self, video_id: str) -> Dict:
        """Like a specific video via API"""
        url = f"https://www.tiktok.com/api/comment/like/{video_id}/"
        try:
            response = self.session.post(url, headers=self.headers)
            return {
                'success': response.status_code == 200,
                'status_code': response.status_code,
                'data': response.json() if response.status_code == 200 else None
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def get_trending_hashtags(self, count: int = 10) -> List[str]:
        """Get trending hashtags"""
        try:
            url = "https://www.tiktok.com/api/trending/hashtag/list/"
            response = self.session.get(url, headers=self.headers)
            if response.status_code == 200:
                data = response.json()
                return [item['hashtag'] for item in data.get('hashtagList', [])[:count]]
            return []
        except:
            return []

class TikTokSeleniumBot:
    """Selenium-based automation bot"""
    
    def __init__(self, headless: bool = False):
        self.setup_driver(headless)
        self.wait = WebDriverWait(self.driver, 15)
        self.safety = TikTokSafetyMeasures()
        self.is_logged_in = False

    def setup_driver(self, headless: bool):
        """Setup Chrome WebDriver"""
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument(f"user-agent={TikTokSafetyMeasures.get_random_user_agent()}")
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)

    def human_delay(self, min_sec: float = 2, max_sec: float = 5) -> float:
        """Add random human-like delay"""
        return self.safety.human_like_delay(min_sec, max_sec)

    def login(self, username: str, password: str) -> bool:
        """Login to TikTok"""
        print("🔐 Logging into TikTok...")
        try:
            self.driver.get("https://www.tiktok.com/login")
            self.human_delay(3, 6)
            
            # Wait for page to load and handle login options
            self.human_delay(5, 8)
            
            # Try to switch to username/password login
            try:
                switch_btn = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Use phone / email / username')]"))
                )
                switch_btn.click()
                self.human_delay(2, 4)
            except:
                print("ℹ️ Username login option not found, continuing...")
            
            # Fill username
            username_field = self.wait.until(
                EC.presence_of_element_located((By.NAME, "username"))
            )
            username_field.clear()
            username_field.send_keys(username)
            self.human_delay(1, 3)
            
            # Fill password
            password_field = self.driver.find_element(By.NAME, "password")
            password_field.clear()
            password_field.send_keys(password)
            self.human_delay(1, 3)
            
            # Click login
            login_btn = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Log in')]")
            login_btn.click()
            
            print("✅ Login successful! Waiting for page to load...")
            self.human_delay(10, 15)
            self.is_logged_in = True
            return True
            
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False

    def follow_from_hashtag(self, hashtag: str, max_follows: int = 5) -> int:
        """Follow users from a specific hashtag"""
        if not self.is_logged_in:
            print("❌ Not logged in. Please login first.")
            return 0
            
        print(f"🔍 Starting to follow users from #{hashtag}...")
        follows_count = 0
        
        try:
            self.driver.get(f"https://www.tiktok.com/tag/{hashtag}")
            self.human_delay(5, 8)
            
            scroll_attempts = 0
            max_scroll_attempts = 5
            
            while follows_count < max_follows and scroll_attempts < max_scroll_attempts:
                try:
                    # Find follow buttons
                    follow_buttons = self.driver.find_elements(
                        By.XPATH, "//button[contains(text(), 'Follow') and not(contains(text(), 'Following'))]"
                    )
                    
                    print(f"📋 Found {len(follow_buttons)} follow buttons")
                    
                    for button in follow_buttons:
                        if follows_count >= max_follows:
                            break
                        
                        try:
                            self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                            self.human_delay(1, 2)
                            
                            button.click()
                            follows_count += 1
                            print(f"✅ Followed user #{follows_count}")
                            self.human_delay(3, 6)
                            
                        except Exception as e:
                            print(f"⚠️ Couldn't click follow button: {e}")
                            continue
                    
                    # Scroll for more content
                    self.driver.execute_script("window.scrollBy(0, 1000)")
                    scroll_attempts += 1
                    self.human_delay(3, 5)
                    
                except Exception as e:
                    print(f"❌ Error during following: {e}")
                    break
            
            print(f"🎯 Total follows completed: {follows_count}")
            return follows_count
            
        except Exception as e:
            print(f"❌ Error accessing hashtag: {e}")
            return follows_count

    def like_videos(self, hashtag: str, max_likes: int = 3) -> int:
        """Like videos from a specific hashtag"""
        print(f"❤️ Liking videos from #{hashtag}...")
        likes_count = 0
        
        try:
            self.driver.get(f"https://www.tiktok.com/tag/{hashtag}")
            self.human_delay(5, 8)
            
            scroll_attempts = 0
            max_scroll_attempts = 3
            
            while likes_count < max_likes and scroll_attempts < max_scroll_attempts:
                try:
                    # Find like buttons
                    like_buttons = self.driver.find_elements(
                        By.XPATH, "//span[contains(@class, 'heart')] | //svg[contains(@aria-label, 'Like')] | //div[contains(@class, 'like')]"
                    )
                    
                    print(f"📋 Found {len(like_buttons)} like buttons")
                    
                    for like_button in like_buttons:
                        if likes_count >= max_likes:
                            break
                        
                        try:
                            self.driver.execute_script("arguments[0].scrollIntoView(true);", like_button)
                            self.human_delay(1, 2)
                            
                            like_button.click()
                            likes_count += 1
                            print(f"❤️ Liked video #{likes_count}")
                            self.human_delay(4, 7)
                            
                        except Exception as e:
                            print(f"⚠️ Couldn't click like button: {e}")
                            continue
                    
                    # Scroll for more content
                    self.driver.execute_script("window.scrollBy(0, 800)")
                    scroll_attempts += 1
                    self.human_delay(3, 5)
                    
                except Exception as e:
                    print(f"❌ Error during liking: {e}")
                    break
            
            print(f"🎯 Total likes completed: {likes_count}")
            return likes_count
            
        except Exception as e:
            print(f"❌ Error accessing hashtag: {e}")
            return likes_count

    def close(self):
        """Close the browser"""
        self.driver.quit()
        print("👋 Browser closed")

class TikTokGrowthStrategy:
    """Strategic growth planning and scheduling"""
    
    def __init__(self):
        self.daily_limits = {
            'follows': 50,
            'likes': 100,
            'comments': 30
        }
        self.today_actions = {
            'follows': 0,
            'likes': 0,
            'comments': 0
        }
        self.last_reset = datetime.now()

    def can_perform_action(self, action_type: str) -> bool:
        """Check if we can perform more actions today"""
        self._check_reset()
        return self.today_actions[action_type] < self.daily_limits[action_type]

    def record_action(self, action_type: str, count: int = 1):
        """Record performed actions"""
        self.today_actions[action_type] += count

    def _check_reset(self):
        """Reset daily counts if it's a new day"""
        now = datetime.now()
        if now.date() > self.last_reset.date():
            self.reset_daily_counts()

    def reset_daily_counts(self):
        """Reset daily action counts"""
        self.today_actions = {key: 0 for key in self.today_actions}
        self.last_reset = datetime.now()
        print("🔄 Daily counts reset")

    def get_remaining_actions(self) -> Dict[str, int]:
        """Get remaining actions for today"""
        self._check_reset()
        return {
            action: max(0, self.daily_limits[action] - self.today_actions[action])
            for action in self.daily_limits
        }

class TikTokGrowthManager:
    """Main manager class for TikTok growth automation"""
    
    def __init__(self, username: str, password: str, headless: bool = False):
        self.username = username
        self.password = password
        self.bot = TikTokSeleniumBot(headless)
        self.strategy = TikTokGrowthStrategy()
        self.safety = TikTokSafetyMeasures()
        self.hashtags = [
            "programming", "coding", "python", "technology", "developer",
            "webdevelopment", "software", "ai", "machinelearning", "datascience"
        ]

    def start(self):
        """Start the growth automation"""
        print("🚀 Starting TikTok Growth Automation")
        print("=" * 50)
        
        # Login first
        if not self.bot.login(self.username, self.password):
            print("❌ Failed to login. Please check your credentials.")
            return
        
        # Main automation loop
        try:
            self.run_growth_cycle()
            
        except KeyboardInterrupt:
            print("\n⏹️ Automation stopped by user")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
        finally:
            self.cleanup()

    def run_growth_cycle(self):
        """Run one complete growth cycle"""
        remaining = self.strategy.get_remaining_actions()
        print(f"📊 Remaining actions today: {remaining}")
        
        # Shuffle hashtags for variety
        random.shuffle(self.hashtags)
        
        for hashtag in self.hashtags:
            if not any(self.strategy.can_perform_action(action) for action in ['follows', 'likes']):
                print("🎯 Daily limits reached for all actions")
                break
            
            print(f"\n{'='*30}")
            print(f"📱 Working on #{hashtag}")
            print(f"{'='*30}")
            
            # Follow users
            if self.strategy.can_perform_action('follows'):
                max_follows = min(3, self.strategy.get_remaining_actions()['follows'])
                if max_follows > 0:
                    follows = self.bot.follow_from_hashtag(hashtag, max_follows)
                    self.strategy.record_action('follows', follows)
                    self.safety.human_delay(10, 15)
            
            # Like videos
            if self.strategy.can_perform_action('likes'):
                max_likes = min(3, self.strategy.get_remaining_actions()['likes'])
                if max_likes > 0:
                    likes = self.bot.like_videos(hashtag, max_likes)
                    self.strategy.record_action('likes', likes)
                    self.safety.human_delay(10, 15)
            
            # Check if we should take a break
            if self.safety.should_take_break():
                self.safety.take_break(2, 5)
        
        print("\n✅ Growth cycle completed!")
        print(f"📊 Today's progress: {self.strategy.today_actions}")

    def cleanup(self):
        """Cleanup resources"""
        self.bot.close()

    def schedule_daily_runs(self):
        """Schedule automated daily runs"""
        print("⏰ Scheduling daily automation...")
        
        # Schedule morning run
        schedule.every().day.at("09:00").do(self.start)
        
        # Schedule afternoon run
        schedule.every().day.at("14:00").do(self.start)
        
        # Schedule evening run
        schedule.every().day.at("19:00").do(self.start)
        
        # Reset counts at midnight
        schedule.every().day.at("00:00").do(self.strategy.reset_daily_counts)
        
        print("✅ Daily schedule set. Press Ctrl+C to stop.")
        
        while True:
            schedule.run_pending()
            time.sleep(60)

def main():
    """Main function"""
    print("🤖 TikTok Growth Bot - Complete Automation Suite")
    print("=" * 50)
    
    # Configuration
    USERNAME = "your_tiktok_username"  # Replace with your username
    PASSWORD = "your_tiktok_password"  # Replace with your password
    HEADLESS = False  # Set to True to run in background
    
    # Initialize manager
    manager = TikTokGrowthManager(USERNAME, PASSWORD, HEADLESS)
    
    try:
        # Ask user for mode
        print("\nSelect mode:")
        print("1. Run once now")
        print("2. Schedule daily automation")
        print("3. Test without login")
        
        choice = input("Enter choice (1-3): ").strip()
        
        if choice == "1":
            manager.start()
        elif choice == "2":
            manager.schedule_daily_runs()
        elif choice == "3":
            print("🧪 Running test mode...")
            # Simple test without login
            bot = TikTokSeleniumBot(HEADLESS)
            bot.driver.get("https://www.tiktok.com")
            time.sleep(5)
            bot.close()
        else:
            print("❌ Invalid choice")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        print("\n👋 Thank you for using TikTok Growth Bot!")

if __name__ == "__main__":
    # Warning message
    print("⚠️  WARNING: Use this script responsibly!")
    print("⚠️  TikTok has strict anti-bot measures")
    print("⚠️  Excessive automation can get your account banned")
    print("⚠️  Always respect TikTok's Terms of Service")
    print("⚠️  Start with small numbers and monitor carefully\n")
    
    time.sleep(2)
    main()