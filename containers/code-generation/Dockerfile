# Grading lane for the code-generation experiment: a bare interpreter, no network at run time, no package installs.
# The image ID is recorded by every grade attempt. Build: docker build -t llm-eval-code-grader containers/code-generation
ARG PYTHON_BASE=python:3.12-slim-bookworm
FROM ${PYTHON_BASE}
# A fixed hash seed makes the order of a set the same in every container, so one program gets one result.
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
RUN useradd --create-home --uid 10001 grader
COPY run_tests.py /opt/grader/run_tests.py
USER grader
WORKDIR /work
# Not -I: isolated mode ignores the environment, and with it the hash seed. -s and -P keep the user site, the script
# directory and the working directory off the import path.
ENTRYPOINT ["python", "-s", "-P", "/opt/grader/run_tests.py"]
