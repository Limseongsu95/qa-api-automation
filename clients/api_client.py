import requests
from typing import Any, Optional


class PostsApiClient:
    """JSONPlaceholder Posts API 요청을 캡슐화한 클라이언트 모듈"""

    def __init__(self, base_url: str = "https://jsonplaceholder.typicode.com", timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json; charset=UTF-8",
            "Accept": "application/json",
        })

    def get_all_posts(self) -> requests.Response:
        """전체 게시글 목록 조회 (GET /posts)"""
        return self.session.get(f"{self.base_url}/posts", timeout=self.timeout)

    def get_post(self, post_id: int) -> requests.Response:
        """특정 게시글 단건 조회 (GET /posts/{id})"""
        return self.session.get(f"{self.base_url}/posts/{post_id}", timeout=self.timeout)

    def create_post(self, payload: dict[str, Any]) -> requests.Response:
        """새 게시글 생성 (POST /posts)"""
        return self.session.post(f"{self.base_url}/posts", json=payload, timeout=self.timeout)

    def update_post(self, post_id: int, payload: dict[str, Any]) -> requests.Response:
        """게시글 전체 수정 (PUT /posts/{id})"""
        return self.session.put(f"{self.base_url}/posts/{post_id}", json=payload, timeout=self.timeout)

    def patch_post(self, post_id: int, payload: dict[str, Any]) -> requests.Response:
        """게시글 일부 수정 (PATCH /posts/{id})"""
        return self.session.patch(f"{self.base_url}/posts/{post_id}", json=payload, timeout=self.timeout)

    def delete_post(self, post_id: int) -> requests.Response:
        """게시글 삭제 (DELETE /posts/{id})"""
        return self.session.delete(f"{self.base_url}/posts/{post_id}", timeout=self.timeout)

    def close(self) -> None:
        """HTTP 세션 종료"""
        self.session.close()
