# Keep Workflow Schema Notes

## Root Keys
Keep workflows usually start with one of these keys:
- `workflow`: The primary key for a workflow definition.
- `alert`: An alias for `workflow` used in some contexts.

## Required Fields
- `id`: A unique identifier for the workflow (e.g., `heartbeat-check`).
- `triggers`: A list of events that trigger the workflow.
- `steps`: A list of actions or providers to execute.

## Common Pitfalls
- **Indentation:** YAML is sensitive to indentation.
- **Provider References:** Steps often refer to `{{ providers.<name> }}`. These are validated as strings during offline parsing.
- **Database Dependency:** Standard Keep CLI fails if it can't find `workflow.db`. Use `validate_keep.py` to bypass this.
