# Data Model: CLI Todo Application

## Entity: Task

Represents a single todo item.

| Field | Type | Required | Description | Constraints |
|-------|------|----------|-------------|-------------|
| `id` | Integer | Yes | Unique identifier | Auto-incremented, > 0 |
| `description` | String | Yes | Content of the task | Non-empty, max 1000 chars |
| `status` | String | Yes | Completion state | Enum: "pending", "completed" |
| `created_at` | String | Yes | Creation timestamp | ISO 8601 format |
| `updated_at` | String | Yes | Last update timestamp | ISO 8601 format |

## Schema: Storage (JSON)

 The root of the JSON file will be a list of Task objects.

```json
[
  {
    "id": 1,
    "description": "Buy groceries",
    "status": "pending",
    "created_at": "2026-01-18T10:00:00Z",
    "updated_at": "2026-01-18T10:00:00Z"
  }
]
```

## State Transitions

- **Create**: New task -> `status: "pending"`
- **Complete**: `status: "pending"` -> `status: "completed"`
- **Update**: content changed -> `updated_at` refreshed
- **Delete**: Removed from list
