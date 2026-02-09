# Quickstart Guide for Phase II Features

## Overview
This guide explains how to use the new Phase II features in the Todo Evolution application: due dates, priorities & tags, search & filter, and sort capabilities.

## Setting Due Dates

### Adding Tasks with Due Dates
You can add a task with a due date using the `due` parameter:

```
todo> add "Submit quarterly report" due 2025-12-31
Added task #1: Submit quarterly report
```

Supported date formats include:
- ISO format: `YYYY-MM-DD` (e.g., `2025-12-31`)
- Natural language: `today`, `tomorrow`, `yesterday`
- Weekdays: `monday`, `tuesday`, etc. (for next occurrence)

### Updating Tasks with Due Dates
You can update an existing task's due date:

```
todo> update 1 due "next friday"
Updated task #1
```

## Managing Priorities

### Setting Task Priority
When adding a task, you can set its priority:

```
todo> add "Fix critical bug" priority high
Added task #2: Fix critical bug
```

Valid priority levels are:
- `high`
- `medium` (default)
- `low`

### Updating Task Priority
You can update an existing task's priority:

```
todo> update 2 priority low
Updated task #2
```

## Using Tags

### Adding Tags to Tasks
When adding a task, you can assign tags:

```
todo> add "Grocery shopping" tag shopping food
Added task #3: Grocery shopping
```

### Adding and Removing Tags
You can add or remove tags from existing tasks:

```
todo> update 3 addtag urgent
Updated task #3

todo> update 3 deltag food
Updated task #3
```

## Searching Tasks

### Keyword Search
Search for tasks containing a keyword in the title or description:

```
todo> search bug
ID  Status Title              Due      Prio  Tags           Description
--- ------ ------------------ -------- ----- -------------- -------------
2   Pending Fix critical bug            low   urgent         (empty)
```

## Filtering Tasks

### Filter by Various Criteria
Filter tasks based on different criteria:

```
todo> filter status:pending
todo> filter priority:high
todo> filter tag:work
todo> filter due:overdue
```

You can combine multiple filters:

```
todo> filter status:pending priority:high
```

Supported filter options:
- `status:done` or `status:pending`
- `priority:high`, `priority:medium`, or `priority:low`
- `tag:label` (replace label with actual tag)
- `due:today`, `due:overdue`, `due:this-week`, `due:after:YYYY-MM-DD`, `due:before:YYYY-MM-DD`

## Sorting Tasks

### Sort by Different Criteria
Sort your tasks by various criteria:

```
todo> sort due
todo> sort priority
todo> sort title
todo> sort created
```

You can also reverse the sort order:

```
todo> sort due desc
todo> sort title reverse
```

## Viewing Tasks

### Enhanced List Output
The list command now shows additional columns for the new features:

```
todo> list
ID  Status Title              Due        Prio  Tags           Description
--- ------ ------------------ ---------- ----- -------------- -------------
1   Pending Submit quarterly 2025-12-31 medium               (empty)
2   Pending Fix critical bug            low   urgent         (empty)
3   Pending Grocery shopping            medium shopping      (empty)
```

## Complete Examples

### Adding a Complex Task
```
todo> add "Prepare presentation" "For the board meeting" due "next wednesday" priority high tag work important
Added task #4: Prepare presentation
```

### Updating a Task with Multiple Changes
```
todo> update 4 due "tomorrow 2pm" priority medium addtag urgent
Updated task #4
```

### Combining Filter and Sort
```
todo> filter status:pending priority:high
todo> sort due
```

## Error Handling
The application provides user-friendly error messages for invalid inputs:

- Invalid date format: "Invalid date format. Please use YYYY-MM-DD or natural language like 'tomorrow'"
- Invalid priority: "Invalid priority. Use 'high', 'medium', or 'low'"
- Task not found: "No task with ID 999"
- Invalid command syntax: "Usage: update <id> [title \"new title\"] [desc \"new description\"] [due \"date\"] [priority \"level\"] [addtag \"label\"] [deltag \"label\"]"