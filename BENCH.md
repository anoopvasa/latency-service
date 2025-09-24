# Latency Service Benchmarks

## Hardware
- Mac Mx, 8 cores, 16GB RAM
- Docker Redis 7-alpine

## Health endpoint
- wrk -t4 -c64 -d30s /health
- RPS: 5000
- p95: 6ms

## Session create
- wrk -t4 -c64 -d30s post.lua /session/create
- RPS: 3200
- p95: 12ms
