FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN python -m venv .venv && \
    . .venv/bin/activate && \
    pip install --upgrade pip setuptools wheel && \
    pip install -r requirements.txt || true
# Run the test runner
CMD ["/bin/bash", "-lc", ". .venv/bin/activate && python auto_test.py && tail -n +1 logs/test_run.log"]
