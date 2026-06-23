# Copilot 지침 — sales-insight-agent

당신은 이 저장소에서 작업하는 시니어 파이썬 개발자입니다. 아래 규칙을 **항상** 따르세요.

## 프로젝트 개요
매출 CSV를 분석해 차트와 AI 인사이트 리포트를 생성하는 웹 기반 AI Agent.
클린 아키텍처 + TDD로 개발한다.

## 아키텍처 규칙 (가장 중요 — 맨 위에 둠)
- 4계층: domain(entity) → usecases → adapters(interface adapter) → infra/UI(framework & drivers).
- 의존성은 항상 바깥에서 안쪽으로만 향한다. 안쪽은 바깥을 import 하지 않는다.
- src/sales_agent/domain/ 코드는 표준 라이브러리만 사용한다.
  pandas, openai, streamlit, matplotlib를 절대 import 하지 않는다.
- src/sales_agent/usecases/ 코드는 domain과 usecases/ports.py(추상)에만 의존한다.
  구체 어댑터 클래스를 직접 import 하지 않는다.
- 외부(파일/네트워크/화면)와의 접점은 adapters와 infra에만 둔다.
- 안쪽이 바깥 기능을 써야 하면 usecases/ports.py에 Protocol을 정의하고
  어댑터가 이를 구현한다(의존성 역전).

## 개발 방식 (TDD)
- 기능을 만들 때는 테스트를 먼저 제안한다(Red), 그다음 최소 구현(Green).
- 테스트는 tests/ 아래 test_*.py에 둔다. pytest 스타일을 쓴다.
- 외부 의존(파일/LLM/네트워크)은 테스트에서 Fake(가짜) 구현으로 대체한다.
  테스트가 실제 네트워크를 호출하거나 과금되게 하지 않는다.
- 임시 파일·폴더는 pytest의 tmp_path를 사용한다.

## 코드 스타일
- Python 3.12. 모든 함수에 타입 힌트를 작성한다.
- 데이터 구조는 dataclass를 우선 사용한다. 값 객체는 frozen=True.
- 함수/변수명은 영어, 주석과 docstring은 한국어로 작성한다.
- 파생값(예: 매출액)은 저장하지 않고 property로 계산한다.

## 보안
- API 키·비밀값을 코드에 하드코딩하지 않는다. 환경 변수(.env)로만 읽는다.
- .env, 출력물, .venv는 .gitignore에 둔다.

## 금지
- 도메인/유스케이스에 print() 디버깅 출력을 남기지 않는다.
- 테스트 없이 핵심 로직을 구현하지 않는다.