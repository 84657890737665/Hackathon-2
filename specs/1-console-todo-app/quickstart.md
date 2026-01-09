# Quickstart Guide: Console Todo Application

## Getting Started

1. Ensure Python 3.13+ is installed on your system
2. Clone or download the application source code
3. Navigate to the application directory
4. Run the application using Python:

```bash
python main.py
```

## Basic Usage

Once the application is running, you can use the following commands:

### Adding a Todo
```
add Buy groceries
```
This will create a new todo item with the title "Buy groceries" and assign it an ID.

### Viewing Todos
```
view
```
This will display all your todo items with their IDs, titles, and statuses.

### Marking a Todo as Complete
```
complete 1
```
This will mark the todo with ID 1 as complete.

### Updating a Todo
```
update 1 Buy groceries and cook dinner
```
This will update the title of the todo with ID 1.

### Deleting a Todo
```
delete 1
```
This will remove the todo with ID 1 from your list.

### Exiting the Application
```
exit
```
This will terminate the application.

## Example Session

```
> add Buy groceries
Todo added with ID: 1
> add Walk the dog
Todo added with ID: 2
> view
ID: 1, Title: Buy groceries, Status: pending
ID: 2, Title: Walk the dog, Status: pending
> complete 1
Todo 1 marked as complete
> view
ID: 1, Title: Buy groceries, Status: complete
ID: 2, Title: Walk the dog, Status: pending
> exit
```

## Troubleshooting

- If you receive an "Unknown command" error, check the spelling of your command
- If you receive an "ID does not exist" error, verify the ID you're using
- If the application crashes, ensure you're using Python 3.13+