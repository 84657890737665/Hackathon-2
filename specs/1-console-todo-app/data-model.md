# Data Model: Console Todo Application

## Todo Entity

**Fields:**
- `id` (integer): Unique identifier for the todo item (auto-generated)
- `title` (string): Title/description of the todo item (required)
- `status` (string): Current status of the todo item (values: "pending", "complete")
- `description` (string, optional): Detailed description of the todo item

**Validation Rules:**
- `id` must be unique across all todo items
- `title` must not be empty or null
- `status` must be one of the allowed values: "pending", "complete"
- `description` can be null or empty

**State Transitions:**
- From "pending" to "complete" when user marks item as complete
- No transition from "complete" back to "pending" (one-way transition)

## Todo Store

**Structure:**
- In-memory dictionary/object where keys are todo IDs and values are Todo entities
- Maintains all active todo items during application runtime

**Operations:**
- Add new todo item to store
- Retrieve todo item by ID
- Update existing todo item
- Delete todo item by ID
- List all todo items
- List todo items by status (pending/complete)