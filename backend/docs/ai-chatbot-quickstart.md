# AI Chatbot Quickstart Guide

This guide will help you get started with the AI Chatbot functionality in the Todo application.

## Overview

The AI Chatbot allows users to manage their todo lists using natural language. The system uses Cohere's API for natural language processing and executes MCP-style tools to perform task operations.

## Prerequisites

Before getting started, ensure you have:

1. A running instance of the backend API
2. A valid Cohere API key
3. A user account with valid JWT token
4. Basic understanding of the REST API structure

## Configuration

### Environment Variables

Make sure to set the following environment variable:

```bash
COHERE_API_KEY=your_cohere_api_key_here
```

### API Endpoint

The chatbot endpoint is located at:
```
POST /chat/{user_id}
```

## Making Requests

### Basic Request Structure

```json
{
  "message": "Your natural language command",
  "conversation_id": null  // or an existing conversation ID
}
```

### Example Requests

#### Adding a Task
```json
{
  "message": "Add a task to buy groceries",
  "conversation_id": null
}
```

#### Listing Tasks
```json
{
  "message": "Show me my tasks",
  "conversation_id": null
}
```

#### Updating a Task
```json
{
  "message": "Update the 'buy groceries' task to 'buy groceries and cook dinner'",
  "conversation_id": 123
}
```

#### Completing a Task
```json
{
  "message": "Mark the 'buy groceries' task as complete",
  "conversation_id": 123
}
```

## Available MCP-Style Tools

The AI chatbot can execute the following tools:

1. **add_task(title, description=null)**: Add a new task
2. **list_tasks(completed=null)**: List tasks (filter by completion status)
3. **update_task(task_id, title=null, description=null, is_completed=null)**: Update a task
4. **complete_task(task_id, is_completed=true)**: Mark task as complete/incomplete
5. **delete_task(task_id)**: Delete a task
6. **get_current_user()**: Get current user info

## Response Format

The API returns responses in the following format:

```json
{
  "conversation_id": 123,
  "response": "Natural language response from the AI",
  "tool_calls": [
    {
      "name": "tool_name",
      "arguments": {"arg1": "value1"}
    }
  ]
}
```

## Frontend Integration

The frontend includes a floating chatbot button that opens a chat panel. The panel communicates with the backend API to process user requests.

## Best Practices

1. **Be specific**: Use clear and specific language when interacting with the chatbot
2. **Provide context**: When referencing tasks, include enough detail to distinguish them
3. **Handle errors gracefully**: The system will provide helpful error messages when commands are unclear
4. **Secure your JWT**: Always protect your authentication tokens

## Troubleshooting

### Common Issues

1. **Authentication errors**: Ensure your JWT token is valid and included in the Authorization header
2. **Cohere API errors**: Verify your COHERE_API_KEY is set correctly
3. **Task not found**: Double-check task names and IDs when referencing specific tasks

### Debugging Tips

- Check the API response for detailed error messages
- Verify that your user ID matches the authenticated user
- Ensure the conversation ID is valid if providing one

## Next Steps

1. Experiment with different natural language commands
2. Integrate the chatbot into your application workflow
3. Customize the frontend chat interface to match your design
4. Monitor usage and refine the AI prompts for better responses