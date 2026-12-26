# Platform Compatibility

## Supported target

| Platform | Target | Status | Notes |
|---|---|---|---|
| Linux | Ubuntu 24.04 LTS | TARGET | Primary development and runtime platform; systemd and Linux isolation candidates |
| CPU | AMD Ryzen 7 5700X | TARGET HARDWARE | Measure scheduling and model throughput; no benchmark yet |
| RAM | 16 GiB DDR4 | CONSTRAINT | Preserve at least 2 GiB headroom; one resident model initially |
| GPU | AMD RX 6700 XT, 12 GiB VRAM | TARGET HARDWARE | Vulkan support must be tested; VRAM is not assumed fully usable |
| Storage | 1 TB NVMe + 500 GB HDD | TARGET HARDWARE | Keep operational state local; record model/artifact placement |
| Desktop | Tauri 2 + React + TypeScript | PROPOSED | GUI is a client, never daemon source of truth |
| CLI | Python | REQUIRED | Must work without desktop and without inference |

## Compatibility rules

- The core must remain useful with CPU-only execution and with no local model configured.
- The system must not require Kubernetes, Redis, RabbitMQ, PostgreSQL, Neo4j, Kafka, Elasticsearch, or hosted observability for local development.
- Background work yields to emergency and interactive workloads.
- Resource limits, provider identity, model quantization, context size, and benchmark results are recorded with qualification evidence.
- OS capability enforcement is Linux-first. Other platforms are not supported claims until IPC, process control, isolation, packaging, and tests are demonstrated.

## Qualification evidence

Required evidence includes Python environment, SQLite schema initialization, IPC round trip, CLI/daemon connection, protocol validation, provider adapter loading, memory/context behavior, workforce/scheduler/supervisor initialization, verification/lifecycle loading, security tools, build, tests, and packaging. None of these are currently demonstrated in this checkout.
