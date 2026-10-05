FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN useradd --create-home --uid 10001 appuser

COPY --chown=appuser:appuser pyproject.toml README.md LICENSE ./
COPY --chown=appuser:appuser bro_skills ./bro_skills
COPY --chown=appuser:appuser tests ./tests
COPY --chown=appuser:appuser .agents/skills ./.agents/skills
COPY --chown=appuser:appuser .agents/knowledge_base ./.agents/knowledge_base
COPY --chown=appuser:appuser .agents/workflows ./.agents/workflows

RUN pip install --no-cache-dir ".[test]" && chown -R appuser:appuser /app

USER appuser

CMD ["pytest", "-q", "-p", "no:cacheprovider"]
