# CLI Contract: Console Todo Application

## Command Interface

The application accepts commands via standard input (stdin) and responds via standard output (stdout).

### Command Format
```
<command> [arguments]
```

### Available Commands

#### ADD
**Description**: Add a new todo item
**Format**: `add <title>`
**Arguments**: 
- `title` (required): The title/description of the new todo item
**Response**: 
- Success: "Todo added with ID: <id>"
- Error: "Error: <error message>"

#### UPDATE
**Description**: Update the title of an existing todo item
**Format**: `update <id> <new_title>`
**Arguments**:
- `id` (required): The ID of the todo item to update
- `new_title` (required): The new title for the todo item
**Response**:
- Success: "Todo <id> updated"
- Error: "Error: <error message>"

#### DELETE
**Description**: Delete an existing todo item
**Format**: `delete <id>`
**Arguments**:
- `id` (required): The ID of the todo item to delete
**Response**:
- Success: "Todo <id> deleted"
- Error: "Error: <error message>"

#### VIEW
**Description**: View all todo items or filter by status
**Format**: `view [status]`
**Arguments**:
- `status` (optional): Filter by status ("pending", "complete"); if omitted, shows all items
**Response**:
- Success: List of todos in format "ID: <id>, Title: <title>, Status: <status>"
- Error: "Error: <error message>"

#### COMPLETE
**Description**: Mark a todo item as complete
**Format**: `complete <id>`
**Arguments**:
- `id` (required): The ID of the todo item to mark as complete
**Response**:
- Success: "Todo <id> marked as complete"
- Error: "Error: <error message>"

#### EXIT
**Description**: Exit the application
**Format**: `exit`
**Arguments**: None
**Response**: Application terminates

### Error Handling
- Invalid command: "Error: Unknown command '<command>'. Available commands: add, update, delete, view, complete, exit"
- Invalid arguments: "Error: Invalid arguments for '<command>'. Usage: <correct usage>"
- Non-existent ID: "Error: Todo with ID <id> does not exist"
- Empty title: "Error: Title cannot be empty"

### Expected Behaviors
- The application maintains an in-memory store of todos
- IDs are assigned sequentially starting from 1
- All operations are synchronous
- The application continues running until the "exit" command is issued