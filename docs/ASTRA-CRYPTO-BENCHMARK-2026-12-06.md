# ASTRA CRYPTO FEDERATION — signature-cost benchmark, 6 December 2026

Measured locally using OpenSSL 3.5.5 runtime, x86_64 AMD EPYC 9V74, container CPU quota equivalent to 4 cores. Reused the native EVP/ctypes interface from the archived v0.5 WAN proof. Three independently generated keys per algorithm, randomized algorithm order (seed 20261206), 5 warmup pairs followed by 100 measured serial sign/verify pairs per trial, 128-byte synthetic messages and public-only verification keys. 1,200 measured pairs; 24 negative controls (changed signature and message, two per algorithm per trial) rejected. No network or disk I/O in the measured interval. Empirical p95 uses floor rank. Numbers in milliseconds, bytes are raw signature bytes only.

| Algorithm | Sign p50 | Sign p95 | Verify p50 | Verify p95 | Signature bytes | Five signatures |
|---|---:|---:|---:|---:|---:|---:|
| Ed25519 | 0.041 | 0.057 | 0.106 | 0.145 | 64 | 320 |
| ML-DSA-65 | 0.780 | 2.120 | 0.172 | 0.214 | 3309 | 16545 |
| ML-DSA-87 | 0.910 | 2.521 | 0.267 | 0.329 | 4627 | 23135 |
| SLH-DSA-SHA2-192f | 24.045 | 26.102 | 1.279 | 1.544 | 35664 | 178320 |

ML-DSA-65 raw signature size is 51.70x Ed25519. Five raw signatures occupy 16,545 bytes rather than 320, before serialization, headers and network overhead. This is a minimum-signature arithmetic comparison, not a measured CometBFT certificate or network throughput. Actual OpenSSL operations, not measurements of CIRCL or CometBFT internals; one host, no HSM, no concurrent or WAN load. Not a security ranking or a claim that one algorithm is superior. No industrial qualification.

Previous actual WAN PQ consensus experiment: https://github.com/Dr-starck66/bio-mimic-x-discovery-factory/actions/runs/46116281263 ; seven validators across two hosted VM architectures, 12 synthetic payments and two scoped application revocations. Same provider and shared tunnel. Institutional independence remains unverified. The current GitHub artifact listing returned no artifacts for that run; original PQ archive independent audit remains unverified.

Proposed paid feasibility benchmark: compare existing client migration procedure with ASTRA coordinated policy migration on identical isolated workloads, with pre-agreed acceptance criteria and retention of adverse results. Measure end-to-end migration delay, failed or duplicate synthetic transactions, p95/p99 latency, bandwidth, and recovery after fault. No access to production, actual funds, or private keys. Separate contract and quotation required. No revenue claimed.