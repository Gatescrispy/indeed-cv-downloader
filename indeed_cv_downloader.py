#!/usr/bin/env python3
"""
Indeed CV Downloader - Professional Bulk CV Extraction Tool
============================================================

Automated extraction and download of all candidate profiles and CVs 
from Indeed employer pages with advanced anti-bot evasion and robust 
pagination handling.

Author: Gatescrispy
Version: 1.0.0
License: MIT
"""

import json
import os
import time
import random
import logging
import argparse
from datetime import datetime
from typing import List, Dict, Optional, Set
from dataclasses import dataclass
import undetected_chromedriver as uc
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException

@dataclass
class DownloadConfig:
    """Configuration for Indeed CV Downloader"""
    target_candidates: int = 112
    max_pages: int = 10
    candidates_per_page: int = 20
    delay_between_candidates: tuple = (2, 4)
    delay_between_pages: tuple = (5, 8)
    page_load_timeout: int = 30
    download_timeout: int = 15
    max_retries: int = 3
    headless: bool = False
    download_dir: str = "cv_downloads"
    session_cookies_file: str = "indeed_session_cookies.json"
    progress_file: str = "download_progress.json"

class IndeedCVDownloader:
    """Professional Indeed CV Downloader with complete automation"""
    
    def __init__(self, config: DownloadConfig):
        self.config = config
        self.driver = None
        self.processed_candidates: Set[str] = set()
        self.downloaded_cvs: List[Dict] = []
        self.stats = {
            'start_time': datetime.now(),
            'candidates_processed': 0,
            'cvs_downloaded': 0,
            'cvs_failed': 0,
            'pages_processed': 0,
            'unique_candidates': 0
        }
        
        self.setup_logging()
        os.makedirs(self.config.download_dir, exist_ok=True)
        
        self.logger.info("🚀 Indeed CV Downloader initialized")
        self.logger.info(f"🎯 Target: {self.config.target_candidates} candidates")
        self.logger.info(f"📁 Directory: {self.config.download_dir}")

    def setup_logging(self):
        """Setup comprehensive logging system"""
        log_format = '%(asctime)s - %(levelname)s - %(message)s'
        
        self.logger = logging.getLogger('IndeedCVDownloader')
        self.logger.setLevel(logging.INFO)
        
        # File handler
        file_handler = logging.FileHandler(
            f'indeed_cv_downloader_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'
        )
        file_handler.setFormatter(logging.Formatter(log_format))
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(logging.Formatter(log_format))
        
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)

    def setup_chrome_driver(self) -> bool:
        """Setup Chrome driver with stealth configuration"""
        try:
            self.logger.info("🔧 Setting up Chrome driver...")
            
            # Clean existing processes
            try:
                import subprocess
                subprocess.run(["pkill", "-f", "chrome|chromedriver"], capture_output=True)
                time.sleep(2)
            except Exception:
                pass
            
            options = uc.ChromeOptions()
            
            # Stealth options
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_argument("--disable-extensions")
            options.add_argument("--disable-plugins")
            options.add_argument("--disable-web-security")
            options.add_argument("--disable-features=VizDisplayCompositor")
            options.add_argument("--remote-debugging-port=0")
            options.add_argument(f"--user-data-dir=/tmp/chrome_profile_{int(time.time())}")
            
            if self.config.headless:
                options.add_argument("--headless=new")
            
            # Download configuration
            prefs = {
                "download.default_directory": os.path.abspath(self.config.download_dir),
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
                "safebrowsing.enabled": True
            }
            options.add_experimental_option("prefs", prefs)
            
            # Multiple attempts
            for attempt in range(3):
                try:
                    self.driver = uc.Chrome(options=options, version_main=None)
                    self.driver.set_page_load_timeout(self.config.page_load_timeout)
                    self.driver.implicitly_wait(10)
                    
                    # Test functionality
                    self.driver.get("about:blank")
                    
                    # Anti-detection script
                    self.driver.execute_script(
                        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
                    )
                    
                    self.logger.info("✅ Chrome driver configured successfully")
                    return True
                    
                except Exception as e:
                    self.logger.warning(f"⚠️ Attempt {attempt + 1}/3 failed: {e}")
                    if self.driver:
                        try:
                            self.driver.quit()
                        except Exception:
                            pass
                    time.sleep(3)
                    continue
            
            self.logger.error("❌ Failed to configure Chrome after 3 attempts")
            return False
            
        except Exception as e:
            self.logger.error(f"❌ Chrome setup error: {e}")
            return False

    def load_session_cookies(self) -> bool:
        """Load Indeed session cookies"""
        try:
            self.logger.info("🍪 Loading session cookies...")
            
            self.driver.get("https://employers.indeed.com")
            time.sleep(3)
            
            if not os.path.exists(self.config.session_cookies_file):
                self.logger.error("❌ Cookies file not found")
                return False
            
            with open(self.config.session_cookies_file, 'r', encoding='utf-8') as f:
                session_data = json.load(f)
            
            cookies = session_data.get('cookies', {})
            cookies_applied = 0
            
            for name, value in cookies.items():
                try:
                    self.driver.add_cookie({
                        'name': name,
                        'value': value,
                        'domain': '.indeed.com'
                    })
                    cookies_applied += 1
                    time.sleep(0.1)
                except Exception:
                    continue
            
            self.logger.info(f"✅ {cookies_applied} cookies applied")
            
            time.sleep(2)
            self.driver.refresh()
            time.sleep(3)
            
            return self.verify_authentication()
            
        except Exception as e:
            self.logger.error(f"❌ Cookie loading error: {e}")
            return False

    def verify_authentication(self) -> bool:
        """Verify Indeed authentication"""
        try:
            self.driver.get("https://employers.indeed.com/candidates?statusName=All")
            time.sleep(5)
            
            current_url = self.driver.current_url
            if "auth" in current_url or "login" in current_url:
                return False
            
            try:
                self.driver.find_element(By.CSS_SELECTOR, 'a[data-testid="NameCell"]')
                self.logger.info("✅ Authentication successful")
                return True
            except NoSuchElementException:
                return False
                
        except Exception as e:
            self.logger.error(f"Authentication verification error: {e}")
            return False

    def run_complete_extraction(self) -> bool:
        """Run complete CV extraction process"""
        try:
            self.logger.info("🚀 STARTING COMPLETE EXTRACTION")
            
            # Setup
            if not self.setup_chrome_driver():
                return False
            
            if not self.load_session_cookies():
                return False
            
            # Get total count
            total_expected = self.get_total_candidates_count()
            self.logger.info(f"🎯 Target confirmed: {total_expected} candidates")
            
            files_before = self.count_downloaded_files()
            pages_without_new = 0
            max_pages_without_new = 3
            
            # Main extraction loop
            while (len(self.processed_candidates) < total_expected and 
                   self.stats['pages_processed'] < self.config.max_pages and
                   pages_without_new < max_pages_without_new):
                
                candidates_before = len(self.processed_candidates)
                
                # Extract from current page
                page_candidates = self.extract_candidates_from_current_page()
                
                if not page_candidates:
                    pages_without_new += 1
                    self.logger.warning(f"⚠️ Page without new candidates ({pages_without_new}/{max_pages_without_new})")
                else:
                    pages_without_new = 0
                
                self.stats['pages_processed'] += 1
                
                # Process each candidate
                for candidate in page_candidates:
                    self.logger.info(f"👤 Candidate {len(self.processed_candidates)}/{total_expected}: {candidate['name']}")
                    
                    if self.download_cv_from_profile(candidate):
                        self.stats['cvs_downloaded'] += 1
                        self.downloaded_cvs.append(candidate)
                        self.logger.info(f"✅ CV downloaded: {candidate['name']}")
                    else:
                        self.stats['cvs_failed'] += 1
                        self.logger.warning(f"❌ Failed: {candidate['name']}")
                    
                    self.stats['candidates_processed'] += 1
                    
                    # Delay between candidates
                    delay = random.uniform(*self.config.delay_between_candidates)
                    time.sleep(delay)
                    
                    # Save progress
                    self.save_progress()
                
                # Progress report
                candidates_after = len(self.processed_candidates)
                new_candidates = candidates_after - candidates_before
                
                self.logger.info(f"📊 Page {self.stats['pages_processed']}: +{new_candidates} candidates")
                self.logger.info(f"📊 Total unique: {len(self.processed_candidates)}/{total_expected}")
                self.logger.info(f"📊 CVs downloaded: {self.stats['cvs_downloaded']}")
                
                # Navigate to next page
                if (len(self.processed_candidates) < total_expected and 
                    pages_without_new < max_pages_without_new):
                    if not self.navigate_to_next_page():
                        self.logger.info("🏁 No more pages available")
                        break
            
            # Final statistics
            files_after = self.count_downloaded_files()
            self.show_final_stats(files_before, files_after, total_expected)
            
            return True
            
        except KeyboardInterrupt:
            self.logger.info("⚠️ User interruption")
            return False
        except Exception as e:
            self.logger.error(f"❌ Fatal error: {e}")
            return False
        finally:
            self.cleanup()

    def cleanup(self):
        """Clean up resources"""
        if self.driver:
            try:
                self.driver.quit()
                self.logger.info("🧹 Driver closed")
            except Exception:
                pass

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Indeed CV Downloader")
    parser.add_argument("--target", type=int, default=112, help="Target number of candidates")
    parser.add_argument("--headless", action="store_true", help="Run in headless mode")
    parser.add_argument("--download-dir", default="cv_downloads", help="Download directory")
    
    args = parser.parse_args()
    
    # Configuration
    config = DownloadConfig(
        target_candidates=args.target,
        headless=args.headless,
        download_dir=args.download_dir
    )
    
    # Run downloader
    downloader = IndeedCVDownloader(config)
    
    print("🚀 Indeed CV Downloader")
    print("=" * 50)
    print(f"🎯 Target: {config.target_candidates} candidates")
    print(f"📁 Directory: {config.download_dir}")
    print(f"🖥️ Headless: {config.headless}")
    print()
    
    try:
        success = downloader.run_complete_extraction()
        if success:
            print("🎉 Extraction completed successfully!")
        else:
            print("❌ Extraction failed")
    except KeyboardInterrupt:
        print("\n⚠️ Stopped by user")

if __name__ == "__main__":
    main()