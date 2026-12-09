FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PU_PUBLIC=1 PORT=10000
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-mpi4py python3-docx g++ openmpi-bin libopenmpi-dev ca-certificates && rm -rf /var/lib/apt/lists/* && useradd --create-home --uid 10001 mpiapp
WORKDIR /app
COPY backend/ ./backend/
COPY web/ ./web/
COPY tests/native_smoke.py ./tests/native_smoke.py
RUN chmod -R a+rX /app
USER mpiapp
RUN python3 tests/native_smoke.py
EXPOSE 10000
CMD ["sh", "-c", "exec python3 backend/server.py --no-browser --port ${PORT:-10000}"]
