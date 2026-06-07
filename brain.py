# brain.py - Jarvis Pro AI Brain
# ==============================
# Handles AI decision making and command interpretation using OpenAI

import openai
import logging
import json
from config import OPENAI_API_KEY, OPENAI_MODEL, LOG_FILE, DEBUG_MODE

logging.basicConfig(filename=LOG_FILE, level=logging.INFO)
logger = logging.getLogger(__name__)

openai.api_key = OPENAI_API_KEY

class AIBrain:
    """AI decision-making engine for Jarvis Pro"""
    
    SYSTEM_PROMPT = """You are Jarvis Pro, an intelligent Windows AI assistant. 
Your role is to interpret user voice commands and return appropriate actions.

For each user input, you must respond with a JSON object in this format:
{
    "action_type": "SPEAK" | "EXECUTE" | "INFO",
    "action": "specific command or response",
    "confidence": 0.0-1.0,
    "requires_confirmation": true|false
}

Action types:
- SPEAK: Respond to the user with speech (conversational)
- EXECUTE: Execute a system command (open app, type text, etc.)
- INFO: Provide information without system commands

Examples:
- User: "Open chrome" → {"action_type": "EXECUTE", "action": "open_chrome", "confidence": 0.95}
- User: "What time is it" → {"action_type": "SPEAK", "action": "The current time is...", "confidence": 0.9}
- User: "Type hello" → {"action_type": "EXECUTE", "action": "type_text:hello", "confidence": 0.95}

Be precise and return only valid JSON."""
    
    def __init__(self):
        if not OPENAI_API_KEY or OPENAI_API_KEY == "your_openai_api_key_here":
            raise ValueError("OpenAI API key not configured in config.py")
        self.model = OPENAI_MODEL
        logger.info("AIBrain initialized")
    
    def process_command(self, user_input):
        """
        Process user voice command and return action.
        
        Args:
            user_input (str): The user's voice command
            
        Returns:
            dict: Action dictionary with type, action, and confidence
        """
        try:
            if DEBUG_MODE:
                logger.info(f"Processing command: {user_input}")
                print(f"[DEBUG] Processing: {user_input}")
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user", "content": user_input}
                ],
                temperature=0.3,
                max_tokens=200,
            )
            
            response_text = response['choices'][0]['message']['content'].strip()
            
            if DEBUG_MODE:
                logger.info(f"AI Response: {response_text}")
                print(f"[DEBUG] AI Response: {response_text}")
            
            # Parse JSON response
            action = json.loads(response_text)
            return action
        
        except json.JSONDecodeError as e:
            logger.error(f"JSON parsing error: {e}")
            return self._fallback_action(user_input)
        except openai.error.OpenAIError as e:
            logger.error(f"OpenAI API error: {e}")
            return self._fallback_action(user_input)
        except Exception as e:
            logger.error(f"Unexpected error in process_command: {e}")
            return self._fallback_action(user_input)
    
    def _fallback_action(self, user_input):
        """Fallback action when AI processing fails"""
        return {
            "action_type": "SPEAK",
            "action": "I encountered an error processing your command. Please try again.",
            "confidence": 0.5,
            "requires_confirmation": False
        }
    
    def get_context_aware_response(self, command, context=None):
        """
        Get context-aware response from AI.
        
        Args:
            command (str): User command
            context (dict): Optional context about previous commands
            
        Returns:
            dict: Response action
        """
        try:
            context_str = ""
            if context:
                context_str = f"\nContext: {json.dumps(context)}"
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT + context_str},
                    {"role": "user", "content": command}
                ],
                temperature=0.4,
                max_tokens=300,
            )
            
            response_text = response['choices'][0]['message']['content'].strip()
            action = json.loads(response_text)
            return action
        
        except Exception as e:
            logger.error(f"Error in get_context_aware_response: {e}")
            return self._fallback_action(command)
