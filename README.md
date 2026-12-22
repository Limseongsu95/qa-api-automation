# QA API Test Automation

공개 REST API([JSONPlaceholder](https://jsonplaceholder.typicode.com/))를 대상으로 **Python + pytest + requests + jsonschema** 기반의 API 테스트 자동화 프레임워크와 **GitHub Actions CI 및 HTML 리포트 자동 생성 파이프라인**을 구축한 포트폴리오입니다.

## 🛠 Tech Stack
- **Language:** Python 3.11
- **Framework & Library:** pytest, requests, jsonschema, pytest-html
- **CI/CD:** GitHub Actions (테스트 자동 실행 및 HTML 리포트 아티팩트 저장)

## 📂 Project Structure
```text
qa-api-automation/
├── clients/
│   └── api_client.py           # HTTP 요청(GET/POST/PUT/PATCH/DELETE) 캡슐화 모듈
├── schemas/
│   └── post_schema.py          # 응답 Contract 검증용 JSON Schema 정의
├── tests/
│   ├── conftest.py             # API 클라이언트 세션 및 공통 데이터 Fixture
│   └── test_posts_api.py       # CRUD, 스키마, SLA, 예외(404) 시나리오
├── .github/workflows/
│   └── api_tests.yml           # Push/PR 시 자동 실행 & pytest-html 리포트 저장
├── requirements.txt
└── README.md
