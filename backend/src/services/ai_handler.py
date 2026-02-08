import os
import json
import re
from typing import Dict, Any, List, Optional
import cohere
from sqlmodel import Session
from ..models.user import User
from .tools import get_available_tools


class AIHandler:
    """
    Handles AI processing using Cohere API for natural language understanding
    and tool calling functionality.
    """
    
    def __init__(self, session: Session, current_user: User):
        self.session = session
        self.current_user = current_user
        cohere_api_key = os.getenv("COHERE_API_KEY")
        if cohere_api_key:
            self.co = cohere.Client(cohere_api_key)
        else:
            self.co = None  # Will use mock responses when API key is not available
        self.tools = get_available_tools(session, current_user)

    def process_natural_language(self, message: str, conversation_id: int) -> Dict[str, Any]:
        """
        Process a natural language message using Cohere and execute appropriate tools.
        
        Args:
            message: The user's natural language message
            conversation_id: The ID of the conversation
            
        Returns:
            Dictionary with response text and any tool calls executed
        """
        # If Cohere API key is not available, return a mock response
        if self.co is None:
            # Simple mock response for testing purposes
            mock_response = self._get_mock_response(message)
            return {
                "response": mock_response,
                "tool_calls": [],
                "tool_results": []
            }

        # Construct a prompt that guides the AI to identify intent and call appropriate tools
        prompt = f"""
        You are an AI assistant that helps users manage their todo list. 
        The user has sent the following message: "{message}"
        
        Available tools:
        1. add_task(title, description=None) - Add a new task
        2. list_tasks(completed=None) - List tasks (completed=True/False/None for all)
        3. update_task(task_id, title=None, description=None, is_completed=None) - Update a task
        4. complete_task(task_id, is_completed=True) - Mark task as complete/incomplete
        5. delete_task(task_id) - Delete a task
        6. get_current_user() - Get current user info
        
        Analyze the user's message and determine:
        1. What the user wants to do
        2. Which tool(s) to call with what parameters
        3. If the request is unclear, ask for clarification
        
        Respond in JSON format with the following structure:
        {{
            "thoughts": "Your reasoning about the user's intent",
            "tool_calls": [
                {{
                    "name": "tool_name",
                    "arguments": {{"arg1": "value1", "arg2": "value2"}}
                }}
            ],
            "response": "A natural language response to the user"
        }}
        
        If no tool is needed, just provide a response.
        """

        try:
            # Call Cohere's chat endpoint (replaces the deprecated generate endpoint)
            response = self.co.chat(
                message=prompt,
                max_tokens=500,
                temperature=0.7,
                # Note: stop_sequences parameter is not available in the chat API
            )

            # Extract the response text
            raw_response = response.text.strip()
            
            # Try to extract JSON from the response
            json_match = re.search(r'\{.*\}', raw_response, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                try:
                    ai_response = json.loads(json_str)
                    
                    # Execute tool calls if any
                    tool_results = []
                    if "tool_calls" in ai_response and ai_response["tool_calls"]:
                        for tool_call in ai_response["tool_calls"]:
                            tool_name = tool_call["name"]
                            arguments = tool_call["arguments"]
                            
                            if tool_name in self.tools:
                                try:
                                    # Call the tool with the provided arguments
                                    result = self.tools[tool_name](**arguments)
                                    tool_results.append({
                                        "tool_name": tool_name,
                                        "result": result
                                    })
                                except Exception as e:
                                    tool_results.append({
                                        "tool_name": tool_name,
                                        "error": str(e),
                                        "result": {"success": False, "error": str(e), "message": f"Error calling {tool_name}: {str(e)}"}
                                    })
                            else:
                                tool_results.append({
                                    "tool_name": tool_name,
                                    "error": f"Unknown tool: {tool_name}",
                                    "result": {"success": False, "error": f"Unknown tool: {tool_name}", "message": f"Unknown tool: {tool_name}"}
                                })
                    
                    # Formulate the final response
                    final_response = ai_response.get("response", "I processed your request.")
                    
                    # Append tool results to the response if there were any
                    if tool_results:
                        for result in tool_results:
                            if result.get("result", {}).get("success", False):
                                final_response += f"\n{result['result']['message']}"
                            elif "error" in result:
                                final_response += f"\nError: {result['result']['message']}"
                    
                    return {
                        "response": final_response,
                        "tool_calls": ai_response.get("tool_calls", []),
                        "tool_results": tool_results
                    }
                except json.JSONDecodeError:
                    # If JSON parsing fails, return the raw response
                    return {
                        "response": raw_response,
                        "tool_calls": [],
                        "tool_results": []
                    }
            else:
                # If no JSON found, return the raw response
                return {
                    "response": raw_response,
                    "tool_calls": [],
                    "tool_results": []
                }
                
        except Exception as e:
            # Handle any errors in the AI processing
            return {
                "response": f"Sorry, I encountered an error processing your request: {str(e)}",
                "tool_calls": [],
                "tool_results": [],
                "error": str(e)
            }

    def _get_mock_response(self, message: str) -> str:
        """
        Generate a mock response when Cohere API key is not available.
        
        Args:
            message: The user's message
            
        Returns:
            Mock response string
        """
        message_lower = message.lower()
        
        if any(phrase in message_lower for phrase in ["hello", "hi", "hey", "greetings"]):
            return "Hello! I'm your AI assistant. I can help you manage your tasks. Note: I'm currently running in demo mode without the Cohere API key."
        elif any(phrase in message_lower for phrase in ["add ", "create ", "new task"]):
            return "I would normally add a task for you. In demo mode, I can't execute this action without the Cohere API key."
        elif any(phrase in message_lower for phrase in ["list", "show", "view", "see", "my tasks"]):
            return "I would normally list your tasks. In demo mode, I can't execute this action without the Cohere API key."
        elif any(phrase in message_lower for phrase in ["complete", "done", "finish"]):
            return "I would normally mark a task as complete. In demo mode, I can't execute this action without the Cohere API key."
        else:
            return f"I received your message: '{message}'. In demo mode, I can't execute actions without the Cohere API key. Please add your COHERE_API_KEY to the backend .env file to enable full functionality."

    def extract_task_info(self, message: str) -> Dict[str, Any]:
        """
        Helper method to extract task information from natural language.
        This is a simplified approach; in practice, you'd use more sophisticated NLP.
        
        Args:
            message: The user's message
            
        Returns:
            Dictionary with extracted information
        """
        # Simple pattern matching to extract task information
        # This is a basic implementation - a real system would use more advanced NLP
        
        # Look for common phrases to identify intent
        message_lower = message.lower()
        
        # Check if it's a request to add a task
        if any(phrase in message_lower for phrase in ["add ", "create ", "new task", "make "]):
            # Extract the task title (everything after common phrases)
            title = message
            for phrase in ["add ", "create ", "new task: ", "new task ", "make "]:
                if phrase in message_lower:
                    idx = message_lower.find(phrase) + len(phrase)
                    title = message[idx:].strip()
                    break
            
            # If there's a description separator, split title and description
            description = None
            for sep in [":", "-", " - ", ":", ";"]:
                if sep in title:
                    parts = title.split(sep, 1)
                    if len(parts) > 1:
                        title = parts[0].strip()
                        description = parts[1].strip()
                        break
            
            return {
                "intent": "add_task",
                "title": title,
                "description": description
            }
        
        # Check if it's a request to list tasks
        if any(phrase in message_lower for phrase in ["list", "show", "view", "see", "my tasks"]):
            completed_filter = None
            if "completed" in message_lower:
                completed_filter = True
            elif "incomplete" in message_lower or "pending" in message_lower:
                completed_filter = False
                
            return {
                "intent": "list_tasks",
                "completed": completed_filter
            }
        
        # Check if it's a request to complete a task
        if any(phrase in message_lower for phrase in ["complete", "done", "finish", "mark as done"]):
            # Try to extract task ID or title
            # This is a simplified approach
            return {
                "intent": "complete_task",
                "task_identifier": message  # Would need more sophisticated parsing in practice
            }
        
        # Default: unrecognized intent
        return {
            "intent": "unknown",
            "raw_message": message
        }