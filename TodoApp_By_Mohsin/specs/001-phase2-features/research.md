# Research for Phase II - Enhanced Todo Features

## Date Parsing Strategy

### Decision: Date Parsing Strategy
**Rationale**: Need to parse various date formats without external dependencies. Will use datetime.strptime with common formats and fallback to natural language parsing if possible. For natural language dates like "tomorrow" or "next week", will implement a simple mapping function that interprets these terms relative to the current date.

**Alternatives considered**: 
- External library (dateutil) - rejected due to stdlib constraint
- Simple regex patterns - insufficient for natural language dates
- Fixed format only - too restrictive for user experience

### Implementation Approach
- Primary: Parse ISO date formats (YYYY-MM-DD) using datetime.strptime
- Secondary: Handle relative dates like "today", "tomorrow", "yesterday" with datetime arithmetic
- Tertiary: Handle weekday names like "monday", "friday" by calculating the next occurrence
- Error handling: Provide clear error messages for unrecognized date formats

## Command Parsing Enhancement

### Decision: Command Parsing Enhancement
**Rationale**: Existing shlex-based parsing needs to handle more complex optional arguments in flexible orders. Will extend the current parsing logic to support named parameters while maintaining backward compatibility.

**Alternatives considered**:
- argparse - not suitable for interactive CLI
- pyparsing - external dependency, stdlib constraint
- Custom recursive descent - overkill for this use case

### Implementation Approach
- Extend the existing shlex.split approach to identify named parameters
- Use a pattern where parameters follow the format: key value or key:value
- Allow flexible ordering of optional parameters
- Maintain positional parameters for required arguments

## Tag Storage and Syntax

### Decision: Tag Storage and Syntax
**Rationale**: Tags will be stored as a simple list[str] and added/removed via addtag/deltag syntax in update command. This provides flexibility while keeping the implementation simple.

**Alternatives considered**:
- Dictionary tags - overcomplicated for this use case
- Tag objects with metadata - unnecessary complexity
- Space-separated tags in quotes - harder to parse than separate arguments

### Implementation Approach
- Store tags as a list of strings in the Task dataclass
- Use addtag and deltag commands in the update command for adding/removing individual tags
- Prevent duplicate tags by checking before adding
- Display tags as comma-separated values in the list output

## Priority Validation

### Decision: Priority Validation
**Rationale**: Priorities will be restricted to "high", "medium", and "low" with case-insensitive input but normalized to lowercase for consistency.

**Implementation Approach**
- Validate input against allowed values: "high", "medium", "low" (case-insensitive)
- Normalize to lowercase for storage
- Provide clear error messages for invalid priority values
- Default to "medium" if no priority is specified

## Search Implementation

### Decision: Search Algorithm
**Rationale**: Implement a simple substring search that looks for the keyword in both title and description fields, case-insensitive.

**Implementation Approach**
- Convert both the search term and the fields to lowercase for comparison
- Use the 'in' operator to check for substring matches
- Return all tasks that match in either title or description
- Consider performance implications for larger datasets (though in-memory limits this concern)

## Filter Implementation

### Decision: Filter Logic
**Rationale**: Implement a flexible filter system that can combine multiple criteria using AND logic.

**Implementation Approach**
- Create separate filter functions for each criterion (status, priority, tag, due date)
- Combine filters using AND logic (all conditions must be met)
- Support special due date filters: today, overdue, this-week, after:date, before:date
- Return filtered list of tasks that meet all specified criteria

## Sort Implementation

### Decision: Sort Mechanism
**Rationale**: Implement a sorting mechanism that can sort by different criteria with optional reverse order.

**Implementation Approach**
- Use the sorted() function with appropriate key functions
- Implement key functions for each sort criterion (created, due, priority, title)
- Support reverse order with a flag
- Maintain stable sort behavior
- Store the current sort order and apply it to list operations until changed