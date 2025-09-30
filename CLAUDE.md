# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

이 프로젝트는 Python 3.12+ 기반의 초기 단계 프로젝트입니다. `uv` 패키지 매니저를 사용합니다.

## 개발 환경 설정

### 패키지 관리
- **패키지 매니저**: `uv` (Python 패키지 매니저)
- **Python 버전**: 3.12 이상 필수

### 의존성 설치
```bash
uv sync
```

### 가상 환경 활성화
```bash
source .venv/bin/activate  # macOS/Linux
```

## 실행 방법

### 메인 프로그램 실행
```bash
python main.py
```

또는 uv를 통해:
```bash
uv run python main.py
```

## 프로젝트 구조

- `main.py`: 프로그램 진입점
- `pyproject.toml`: 프로젝트 메타데이터 및 의존성 정의
- `uv.lock`: uv 패키지 매니저의 잠금 파일

## 중요 사항

- 이 프로젝트는 초기 단계이므로 아키텍처가 아직 정의되지 않았습니다
- 새로운 의존성 추가 시 `pyproject.toml`에 명시하고 `uv sync` 실행
- `.venv` 디렉토리는 git에서 무시됩니다