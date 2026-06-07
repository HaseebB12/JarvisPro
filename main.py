#!/usr/bin/env python3
# main.py - Jarvis Pro Main Application
# ====================================
# Main orchestration and event loop for Jarvis Pro

import logging
import sys
from voice import VoiceHandler
from brain import AIBrain
from actions import ActionExecutor
from config import (
    LISTEN_ON_STARTUP, AUTO_RESPOND, MAX_RETRY_ATTEMPTS,
    LOG_FILE, DEBUG_MODE, FLEX_MODE_ENABLED
)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class JarvisPro:
    """Main Jarvis Pro application"""
    
    def __init__(self):
        print("\n" + "="*50)
        print("🤖 JARVIS PRO - AI VOICE ASSISTANT")
        print("="*50)
        print("Initializing components...\n")
        
        try:
            self.voice = VoiceHandler()
            self.brain = AIBrain()
            self.executor = ActionExecutor()
            self.running = False
            self.command_count = 0
            logger.info("Jarvis Pro initialized successfully")
            print("✅ All systems initialized and ready!\n")
        except Exception as e:
            logger.error(f"Initialization error: {e}")
            print(f"❌ Initialization failed: {e}")
            sys.exit(1)
    
    def run(self):
        """Main event loop"""
        self.running = True
        logger.info("Jarvis Pro started")
        
        print("="*50)
        print("COMMANDS:")
        print("  • Say 'Jarvis' + command to activate")
        print("  • Examples: 'Open chrome', 'Type hello'")
        print("  • Type 'flex' to start flex demo")
        print("  • Type 'quit' to exit")
        print("="*50)
        print("\n🎤 Waiting for wake word...\n")
        
        try:
            while self.running:
                # Listen for wake word
                wake_detected = self.voice.listen_for_wake_word()
                
                if wake_detected:
                    print("\n✨ Wake word detected!\n")
                    self.voice.speak("Listening for command")
                    
                    # Get command from user
                    command = self.voice.listen_for_command()
                    
                    if command:
                        self.process_command(command)
                    else:
                        self.voice.speak("Sorry, I didn't catch that. Please try again.")
                    
                    print("\n🎤 Waiting for next command...\n")
        
        except KeyboardInterrupt:
            print("\n\n⏹️  Shutting down...")
            self.shutdown()
        except Exception as e:
            logger.error(f"Runtime error: {e}")
            print(f"❌ Runtime error: {e}")
            self.shutdown()
    
    def process_command(self, command):
        """
        Process a voice command through the AI brain and execute actions.
        
        Args:
            command (str): The voice command from user
        """
        self.command_count += 1
        logger.info(f"Command #{self.command_count}: {command}")
        
        if DEBUG_MODE:
            print(f"[DEBUG] Processing: {command}\n")
        
        # Check for special commands first
        if command.lower() == 'flex' or 'flex' in command.lower():
            self._handle_flex_mode()
            return
        
        if command.lower() in ['quit', 'exit', 'stop']:
            print("\n👋 Goodbye!\n")
            self.shutdown()
            return
        
        # Send to AI brain for processing
        try:
            print("🧠 Analyzing command...\n")
            action = self.brain.process_command(command)
            
            if DEBUG_MODE:
                print(f"[DEBUG] AI Action: {action}\n")
            
            # Execute the action
            success, message = self.executor.execute_action(action)
            
            # Provide feedback
            if success:
                print(f"✅ {message}\n")
                if AUTO_RESPOND:
                    self.voice.speak(message)
                logger.info(f"Command executed successfully: {message}")
            else:
                print(f"❌ {message}\n")
                self.voice.speak("Failed to execute command")
                logger.warning(f"Command failed: {message}")
        
        except Exception as e:
            logger.error(f"Error processing command: {e}")
            error_msg = "An error occurred while processing your command"
            print(f"❌ {error_msg}\n")
            self.voice.speak(error_msg)
    
    def _handle_flex_mode(self):
        """Handle Flex Mode demonstration"""
        print("\n" + "="*50)
        print("⚡ FLEX MODE ACTIVATED")
        print("="*50)
        self.voice.speak("Initiating flex mode demonstration")
        
        success, message = self.executor.flex_mode_demo()
        
        if success:
            print(f"\n✅ {message}")
            self.voice.speak(message)
            logger.info("Flex Mode completed successfully")
        else:
            print(f"\n❌ {message}")
            self.voice.speak("Flex mode encountered an error")
            logger.error("Flex Mode failed")
    
    def shutdown(self):
        """Graceful shutdown"""
        self.running = False
        self.voice.stop_listening()
        logger.info(f"Jarvis Pro shutting down. Total commands: {self.command_count}")
        print("\n✅ Jarvis Pro stopped.\n")
        sys.exit(0)

def main():
    """Entry point"""
    try:
        jarvis = JarvisPro()
        jarvis.run()
    except Exception as e:
        logger.critical(f"Critical error: {e}")
        print(f"\n❌ Critical error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
