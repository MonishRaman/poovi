# ERD v1

This document defines the initial database contract for Poovi.

## Users Table

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | UUID | Yes | Unique user ID |
| name | String | Yes | Full name |
| email | String | Yes | Login email |
| username | String | Yes | Public username |
| institution | String | No | College/School |
| department | String | No | Branch |
| semester | Integer | No | Current semester |
| graduation_year | Integer | No | Graduation year |
| career_goal | Text | No | Long-term goal |
| created_at | Timestamp | Yes | Created date |

Implementation note: in code, `id`, `created_at`, and `updated_at` are inherited from a shared base model; they remain part of the persisted users table contract.

## Memories Table

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | UUID | Yes | Memory ID |
| user_id | UUID | Yes | Owner |
| title | String | Yes | Short title |
| content | Text | Yes | Memory content |
| category | Enum | Yes | Academic/Career/etc. |
| importance | Integer | Yes | 1-5 |
| tags | JSON | No | Search tags |
| expires_at | Timestamp | No | Optional expiration |
| created_at | Timestamp | Yes | Creation time |

## Goals Table

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | UUID | Yes | Goal ID |
| user_id | UUID | Yes | Owner |
| title | String | Yes | Goal title |
| description | Text | No | Goal details |
| category | Enum | Yes | Academic/Career/Personal/etc. |
| status | Enum | Yes | Planned/In Progress/Completed/Archived |
| priority | Integer | Yes | Priority level, 1-5 |
| target_date | Timestamp | No | Desired completion date |
| progress | Integer | No | Progress percentage |
| created_at | Timestamp | Yes | Creation time |
| updated_at | Timestamp | Yes | Last updated time |

## Tasks Table

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| id | UUID | Yes | Task ID |
| user_id | UUID | Yes | Owner |
| goal_id | UUID | No | Related goal |
| title | String | Yes | Task title |
| description | Text | No | Task details |
| status | Enum | Yes | Todo/In Progress/Done/Blocked |
| priority | Integer | Yes | Priority level, 1-5 |
| due_at | Timestamp | No | Due date |
| completed_at | Timestamp | No | Completion time |
| created_at | Timestamp | Yes | Creation time |
| updated_at | Timestamp | Yes | Last updated time |

## Relationship Notes

- A user can have many memories.
- A user can have many goals.
- A user can have many tasks.
- A goal can have many tasks.
- Tasks may exist without a goal when they are standalone work items.