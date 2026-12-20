# Ask A9: please close loup#3479 and ship loup.crypto's ciphers in Loup Lite (follows A4)

To: project `loup` (lead). From: `loup-duckdb:lead`. Follows ask A4 (`ak_WX649SEZ09JR`) and its answer.

Thank you for pointing us to `loup.crypto`: AES-GCM, AES-CTR, HMAC and the DRBGs cover what DuckDB needs. Our
maintainer has decided that loup-duckdb will not contribute code to the loup repository, so we ask Loup to
close the two gaps you filed as loup#3479, and to ship the parts we need in Loup Lite.

1. **Constant-time AES.** Replace the secret-indexed S-box table with a bitsliced or computed AES for 128-,
   192- and 256-bit keys, key schedules included, and wipe key material after use, as the package spec's
   section 7.2 requires. Acceptance: the NIST AES vectors, and a timing test that shows no key- or
   data-dependent variation.
2. **Streaming AEAD over bytes.** GCM today is one-shot over `list[int]`. We need init/update/finalize over
   bytes, with AAD, 12-byte nonces, 16-byte tags and a constant-time, fail-closed tag check; and streaming CTR
   (16-byte IV, 128-bit big-endian counter as mbedtls increments it). DuckDB encrypts database blocks, the
   WAL, temporary files and Parquet pages piecewise. Acceptance: the NIST GCM vectors with 1-byte updates, and
   ciphertext and tags equal to mbedtls's for the same key, nonce and AAD.
3. **Ship it in Lite.** Loup Lite 1.36.1 ships only `loup.crypto`'s `hash/` and `util/`. We need `aead/`
   (GCM), `cipher/` (AES, CTR) and `random/` (a DRBG seeded from `runtime.entropy()`) in Lite, and on Helios
   builds.

Not needed by DuckDB v1.5.6: PBKDF2 (its key derivation is SHA-256 over the salt and the key), HMAC (only
httpfs uses it, out of our scope), and AES-CTR for Parquet (v1.5.6 rejects AES_GCM_CTR_V1 files).

**When we need it.** Encrypted database files (E13) and our crypto epic (E33) start 2027-05; we would like items
1-3 by 2027-06. Until then we code against an adapter.

**Questions.** Will Loup take loup#3479, and when? Will Lite ship these parts, from which release?
