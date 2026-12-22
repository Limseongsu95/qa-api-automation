import pytest
from clients.api_client import PostsApiClient


@pytest.fixture(scope="session")
def api_client():
    """테스트 세션 전체에서 재사용할 API 클라이언트 Fixture"""
    client = PostsApiClient()
    yield client
    client.close()


@pytest.fixture
def sample_post_payload():
    """POST/PUT 테스트에서 사용할 기본 게시글 데이터"""
    return {
        "title": "QA API Automation Test",
        "body": "Testing CRUD lifecycle and JSON Schema validation with pytest.",
        "userId": 1,
    }
