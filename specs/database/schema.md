# Database Schema (PostgreSQL)

## Tables

### users (Managed by Better Auth)
- id: text (primary key)
- email: text (unique, not null)
- name: text
- created_at: timestamp with time zone (default: now())

### tasks
- id: integer (primary key, autoincrement)
- user_id: text (foreign key -> users.id, not null)
- title: varchar(200) (not null)
- description: text
- completed: boolean (default: false)
- created_at: timestamp with time zone (default: now())
- updated_at: timestamp with time zone (default: now())

## Relationships
- A **User** can have many **Tasks**.
- Each **Task** belongs to exactly one **User**.

## Indexes
- Index on `tasks.user_id` for fast filtering.