# actions.py - Jarvis Pro System Actions
# =====================================
# Handles execution of system commands and automation tasks

import subprocess
import pyautogui
import time
import logging
import platform
from config import AUTO_OPEN_APPS, FLEX_MODE_DEMO_COMMANDS, LOG_FILE, DEBUG_MODE

logging.basicConfig(filename=LOG_FILE, level=logging.INFO)
logger = logging.getLogger(__name__)

# Disable pyautogui failsafe
pyautogui.FAILSAFE = False

class ActionExecutor:
    """Executes system commands and automation tasks"""
    
    def __init__(self):
        self.os_type = platform.system()  # 'Windows', 'Darwin', 'Linux'
        self.command_history = []
        if DEBUG_MODE:
            logger.info(f"ActionExecutor initialized on {self.os_type}")
    
    def execute_action(self, action_dict):
        """
        Execute an action based on the action dictionary.
        
        Args:
            action_dict (dict): Action dictionary from AI Brain
            
        Returns:
            tuple: (success: bool, message: str)
        """
        action_type = action_dict.get('action_type', 'SPEAK')
        action = action_dict.get('action', '')
        
        try:
            if action_type == 'EXECUTE':
                return self._execute_command(action)
            elif action_type == 'SPEAK':
                return True, action
            elif action_type == 'INFO':
                return True, action
            else:
                return False, "Unknown action type"
        
        except Exception as e:
            logger.error(f"Error executing action: {e}")
            return False, f"Error executing action: {str(e)}"
    
    def _execute_command(self, command):
        """
        Execute a system command.
        
        Args:
            command (str): Command to execute (can include parameters)
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            # Parse command format: "action:param1:param2"
            parts = command.split(':')
            action = parts[0].lower()
            
            if DEBUG_MODE:
                logger.info(f"Executing command: {action}")
                print(f"[DEBUG] Executing: {action}")
            
            if action == 'open_chrome':
                return self.open_application('chrome')
            
            elif action == 'open_notepad':
                return self.open_application('notepad')
            
            elif action == 'open_calculator':
                return self.open_application('calculator')
            
            elif action == 'type_text' and len(parts) > 1:
                text_to_type = ':'.join(parts[1:])
                return self.type_text(text_to_type)
            
            elif action == 'click' and len(parts) > 2:
                x = int(parts[1])
                y = int(parts[2])
                return self.click_position(x, y)
            
            elif action == 'move_mouse' and len(parts) > 2:
                x = int(parts[1])
                y = int(parts[2])
                return self.move_mouse(x, y)
            
            elif action == 'key_press' and len(parts) > 1:
                key = parts[1]
                return self.press_key(key)
            
            elif action == 'run_program' and len(parts) > 1:
                program = ':'.join(parts[1:])
                return self.run_program(program)
            
            else:
                return False, f"Unknown command: {action}"
        
        except Exception as e:
            logger.error(f"Error in _execute_command: {e}")
            return False, str(e)
    
    def open_application(self, app_name):
        """
        Open a Windows application.
        
        Args:
            app_name (str): Application name (chrome, notepad, etc.)
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            app_lower = app_name.lower()
            
            if app_lower in AUTO_OPEN_APPS:
                command = AUTO_OPEN_APPS[app_lower]
                if self.os_type == 'Windows':
                    subprocess.Popen(command, shell=True)
                else:
                    subprocess.Popen(command.split())
                
                logger.info(f"Opened application: {app_name}")
                return True, f"Opening {app_name}..."
            else:
                return False, f"Application {app_name} not configured"
        
        except Exception as e:
            logger.error(f"Error opening application {app_name}: {e}")
            return False, f"Failed to open {app_name}"
    
    def type_text(self, text):
        """
        Type text using keyboard automation.
        
        Args:
            text (str): Text to type
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            time.sleep(0.5)  # Brief delay before typing
            pyautogui.typewrite(text, interval=0.05)
            logger.info(f"Typed text: {text}")
            return True, f"Typed: {text}"
        except Exception as e:
            logger.error(f"Error typing text: {e}")
            return False, f"Failed to type text"
    
    def click_position(self, x, y):
        """
        Click at specific screen coordinates.
        
        Args:
            x (int): X coordinate
            y (int): Y coordinate
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            pyautogui.click(x, y)
            logger.info(f"Clicked at position ({x}, {y})")
            return True, f"Clicked at position ({x}, {y})"
        except Exception as e:
            logger.error(f"Error clicking: {e}")
            return False, "Failed to click"
    
    def move_mouse(self, x, y, duration=0.5):
        """
        Move mouse to specific coordinates.
        
        Args:
            x (int): X coordinate
            y (int): Y coordinate
            duration (float): Duration of movement in seconds
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            pyautogui.moveTo(x, y, duration=duration)
            logger.info(f"Moved mouse to ({x}, {y})")
            return True, f"Moved mouse to ({x}, {y})"
        except Exception as e:
            logger.error(f"Error moving mouse: {e}")
            return False, "Failed to move mouse"
    
    def press_key(self, key):
        """
        Press a specific key.
        
        Args:
            key (str): Key to press (e.g., 'enter', 'space', 'alt')
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            pyautogui.press(key)
            logger.info(f"Pressed key: {key}")
            return True, f"Pressed key: {key}"
        except Exception as e:
            logger.error(f"Error pressing key: {e}")
            return False, f"Failed to press key: {key}"
    
    def run_program(self, program_path):
        """
        Run a program/script.
        
        Args:
            program_path (str): Path to program or command
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            if self.os_type == 'Windows':
                subprocess.Popen(program_path, shell=True)
            else:
                subprocess.Popen(program_path.split())
            
            logger.info(f"Ran program: {program_path}")
            return True, f"Running {program_path}"
        except Exception as e:
            logger.error(f"Error running program: {e}")
            return False, f"Failed to run program"
    
    def flex_mode_demo(self):
        """
        Run Flex Mode demonstration.
        Shows Jarvis Pro's automation capabilities.
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            logger.info("Starting Flex Mode demonstration")
            print("\n⚡ FLEX MODE ACTIVATED - Watch as Jarvis Pro demonstrates automation...\n")
            
            # Open Chrome
            self.open_application('chrome')
            time.sleep(2)
            
            # Type in opened application
            self.type_text("Jarvis Pro Automation")
            time.sleep(1)
            
            # Open Notepad
            self.open_application('notepad')
            time.sleep(2)
            
            # Type in notepad
            self.type_text("System automation in action!")
            
            logger.info("Flex Mode demonstration completed")
            return True, "Flex Mode demonstration completed!"
        
        except Exception as e:
            logger.error(f"Error in flex mode: {e}")
            return False, "Flex Mode failed"
