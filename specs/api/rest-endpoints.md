# REST API Endpoints
All endpoints require a JWT token in the header: `Authorization: Bearer <token>`

## Endpoints
- **GET /api/tasks**: List all tasks for the logged-in user.
- **POST /api/tasks**: Create a new task.
- **GET /api/tasks/{id}**: Get task details.
- **PUT /api/tasks/{id}**: Update a task.
- **DELETE /api/tasks/{id}**: Delete a task.
- **PATCH /api/tasks/{id}/complete**: Toggle completion.