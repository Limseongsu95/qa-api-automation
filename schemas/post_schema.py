"""Posts API 응답 구조(Contract) 검증을 위한 JSON Schema 정의"""

POST_SCHEMA = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "integer", "minimum": 1},
        "id": {"type": "integer", "minimum": 1},
        "title": {"type": "string", "minLength": 1},
        "body": {"type": "string", "minLength": 1},
    },
    "additionalProperties": False,
}

POST_LIST_SCHEMA = {
    "type": "array",
    "minItems": 1,
    "items": POST_SCHEMA,
}
