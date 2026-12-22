import pytest
from jsonschema import validate
from schemas.post_schema import POST_SCHEMA, POST_LIST_SCHEMA

MAX_RESPONSE_TIME_SEC = 2.0


class TestPostsRead:
    """게시글 조회(GET) 및 스키마·응답속도(SLA) 검증"""

    def test_get_all_posts_schema_and_sla(self, api_client):
        """전체 목록 조회 시 200 OK, SLA(2초 이내), 배열 JSON Schema 검증"""
        response = api_client.get_all_posts()

        assert response.status_code == 200
        assert response.elapsed.total_seconds() < MAX_RESPONSE_TIME_SEC

        body = response.json()
        validate(instance=body, schema=POST_LIST_SCHEMA)
        assert len(body) == 100

    @pytest.mark.parametrize("post_id", [1, 50, 100])
    def test_get_single_post_by_id(self, api_client, post_id):
        """경계값(1, 50, 100) ID 단건 조회 시 데이터 일치 및 스키마 검증"""
        response = api_client.get_post(post_id)

        assert response.status_code == 200
        assert response.elapsed.total_seconds() < MAX_RESPONSE_TIME_SEC

        body = response.json()
        validate(instance=body, schema=POST_SCHEMA)
        assert body["id"] == post_id

    def test_get_non_existent_post_returns_404(self, api_client):
        """존재하지 않는 ID 조회 시 404 Not Found 반환 (예외 테스트)"""
        response = api_client.get_post(999999)

        assert response.status_code == 404
        assert response.json() == {}


class TestPostsWrite:
    """게시글 생성/수정/삭제(POST, PUT, PATCH, DELETE) 라이프사이클 검증"""

    def test_create_post(self, api_client, sample_post_payload):
        """새 게시글 생성(POST) 시 201 Created 및 요청 데이터 반영 검증"""
        response = api_client.create_post(sample_post_payload)

        assert response.status_code == 201
        body = response.json()
        validate(instance=body, schema=POST_SCHEMA)
        assert body["title"] == sample_post_payload["title"]
        assert body["body"] == sample_post_payload["body"]
        assert body["userId"] == sample_post_payload["userId"]

    def test_update_post_put(self, api_client, sample_post_payload):
        """게시글 전체 수정(PUT) 시 200 OK 및 변경 값 검증"""
        updated_payload = {
            **sample_post_payload,
            "id": 1,
            "title": "Updated Title via PUT",
        }
        response = api_client.update_post(1, updated_payload)

        assert response.status_code == 200
        body = response.json()
        validate(instance=body, schema=POST_SCHEMA)
        assert body["id"] == 1
        assert body["title"] == "Updated Title via PUT"

    def test_patch_post(self, api_client):
        """게시글 일부 수정(PATCH) 시 지정한 필드만 갱신되는지 검증"""
        patch_payload = {"title": "Patched Title Only"}
        response = api_client.patch_post(1, patch_payload)

        assert response.status_code == 200
        body = response.json()
        validate(instance=body, schema=POST_SCHEMA)
        assert body["title"] == "Patched Title Only"

    def test_delete_post(self, api_client):
        """게시글 삭제(DELETE) 시 200 OK 검증"""
        response = api_client.delete_post(1)

        assert response.status_code == 200
