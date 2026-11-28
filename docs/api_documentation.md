# API documentation

Run the API using `uvicorn backend.app.main:app --reload`, then open `/docs`.

Protected endpoints require `Authorization: Bearer <access_token>`. Obtain a token from `POST /auth/login`.

Key route groups:
- `/auth/*`
- `/products`
- `/orders`
- `/inventory`
- `/competitors`
- `/ml/*`
- `/pricing/*`
- `/monitoring/*`
- `/alerts`
- `/dashboard/*`
