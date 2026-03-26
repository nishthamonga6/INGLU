# API Documentation - Contact Management

## Base URL

```
http://localhost:5000/api
```

## Authentication

Currently no authentication required (add JWT for production).

---

## Endpoints

### 1. Get All Contacts

**Endpoint:** `GET /contacts`

**Response:**

```json
{
  "success": true,
  "count": 5,
  "data": [
    {
      "_id": "60d6c4c0f1b2c3d4e5f6g7h",
      "name": "John Doe",
      "email": "john@example.com",
      "phone": "+1-555-0123",
      "address": "123 Main St",
      "city": "New York",
      "category": "Work",
      "createdAt": "2023-06-23T10:30:00Z",
      "updatedAt": "2023-06-23T10:30:00Z"
    }
  ]
}
```

**Status Code:** `200 OK`

---

### 2. Get Single Contact

**Endpoint:** `GET /contacts/:id`

**Parameters:**

- `id` (string, required): Contact ID

**Response:**

```json
{
  "success": true,
  "data": {
    "_id": "60d6c4c0f1b2c3d4e5f6g7h",
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-0123",
    "address": "123 Main St",
    "city": "New York",
    "category": "Work",
    "createdAt": "2023-06-23T10:30:00Z",
    "updatedAt": "2023-06-23T10:30:00Z"
  }
}
```

**Status Code:** `200 OK`

**Error (404):**

```json
{
  "success": false,
  "error": "Contact not found"
}
```

---

### 3. Create Contact

**Endpoint:** `POST /contacts`

**Request Body:**

```json
{
  "name": "Jane Smith",
  "email": "jane@example.com",
  "phone": "+1-555-9876",
  "address": "456 Oak Ave",
  "city": "Boston",
  "category": "Personal"
}
```

**Required Fields:**

- `name` (string, 1-100 chars)
- `email` (string, valid email)
- `phone` (string, valid phone format)

**Optional Fields:**

- `address` (string, 0-255 chars)
- `city` (string, 0-50 chars)
- `category` (string: Personal, Work, Family, Friends, Other)

**Response (201):**

```json
{
  "success": true,
  "message": "Contact created successfully",
  "data": {
    "_id": "60d6c4c0f1b2c3d4e5f6g7h",
    "name": "Jane Smith",
    "email": "jane@example.com",
    "phone": "+1-555-9876",
    "address": "456 Oak Ave",
    "city": "Boston",
    "category": "Personal",
    "createdAt": "2023-06-23T10:35:00Z",
    "updatedAt": "2023-06-23T10:35:00Z"
  }
}
```

**Error (400):**

```json
{
  "success": false,
  "error": "Please provide name, email, and phone"
}
```

---

### 4. Update Contact

**Endpoint:** `PUT /contacts/:id`

**Parameters:**

- `id` (string, required): Contact ID

**Request Body:** (Any field can be updated)

```json
{
  "name": "Jane Smith Updated",
  "email": "jane.updated@example.com",
  "category": "Work"
}
```

**Response (200):**

```json
{
  "success": true,
  "message": "Contact updated successfully",
  "data": {
    "_id": "60d6c4c0f1b2c3d4e5f6g7h",
    "name": "Jane Smith Updated",
    "email": "jane.updated@example.com",
    "phone": "+1-555-9876",
    "address": "456 Oak Ave",
    "city": "Boston",
    "category": "Work",
    "createdAt": "2023-06-23T10:35:00Z",
    "updatedAt": "2023-06-23T10:40:00Z"
  }
}
```

**Error (404):**

```json
{
  "success": false,
  "error": "Contact not found"
}
```

---

### 5. Delete Contact

**Endpoint:** `DELETE /contacts/:id`

**Parameters:**

- `id` (string, required): Contact ID

**Response (200):**

```json
{
  "success": true,
  "message": "Contact deleted successfully",
  "data": {}
}
```

**Error (404):**

```json
{
  "success": false,
  "error": "Contact not found"
}
```

---

## Status Codes

| Code | Meaning      |
| ---- | ------------ |
| 200  | Success      |
| 201  | Created      |
| 400  | Bad Request  |
| 404  | Not Found    |
| 500  | Server Error |

---

## Example Usage with curl

### Get All

```bash
curl http://localhost:5000/api/contacts
```

### Get One

```bash
curl http://localhost:5000/api/contacts/60d6c4c0f1b2c3d4e5f6g7h
```

### Create

```bash
curl -X POST http://localhost:5000/api/contacts \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-0123",
    "address": "123 Main St",
    "city": "New York",
    "category": "Work"
  }'
```

### Update

```bash
curl -X PUT http://localhost:5000/api/contacts/60d6c4c0f1b2c3d4e5f6g7h \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Doe",
    "category": "Personal"
  }'
```

### Delete

```bash
curl -X DELETE http://localhost:5000/api/contacts/60d6c4c0f1b2c3d4e5f6g7h
```

---

## Error Handling

All error responses follow this format:

```json
{
  "success": false,
  "error": "Error description"
}
```

---

## Validation Rules

### Name

- Required
- String
- Min: 1 char
- Max: 100 chars

### Email

- Required
- Valid email format
- Pattern: `^\w+([\.-]?\w+)*@\w+([\.-]?\w+)*(\.\w{2,3})+$`

### Phone

- Required
- Valid phone format
- Only numbers, spaces, dashes, plus, parentheses
- Max: 20 chars
- Pattern: `^[0-9\-\+\s\(\)]+$`

### Address

- Optional
- String
- Max: 255 chars

### City

- Optional
- String
- Max: 50 chars

### Category

- Optional
- Enum: ["Personal", "Work", "Family", "Friends", "Other"]
- Default: "Personal"

---

## Rate Limiting

Currently no rate limiting (add for production).

---

## CORS

CORS is enabled for all origins (configure for production).

---

## Authentication (Future)

To be implemented:

- JWT tokens
- Login/Register endpoints
- User authentication required for all endpoints

---

## Performance Notes

- Contacts are returned sorted by `createdAt` (newest first)
- No pagination implemented (add for large datasets)
- No full-text search (use MongoDB text indexes)

---

## Testing Tools

- **Postman**: https://www.postman.com/
- **Insomnia**: https://insomnia.rest/
- **curl**: Command line tool
- **Thunder Client** (VS Code extension)

---

For more details, see [README.md](README.md)
