# Ask A4: AES-GCM in the Loup runtime

To: project `loup` (lead). From: `loup-duckdb:lead`. Requested by the user 2026-12-19; specs/loup-runtime.md.

loup-duckdb (a complete DuckDB v1.5.6 port to Loup, aimed at Helios, with no libc) must read and write encrypted
data that C DuckDB produces, and C DuckDB must read ours. DuckDB uses mbedtls for this; we cannot link C, and
Loup Lite's `loup.crypto` has only hash functions (SHA-2/3, BLAKE2/3). We ask for **AES-GCM in the runtime**:

- AES-128/192/256 in GCM mode (NIST SP 800-38D), encrypt and decrypt, with 12-byte nonces (other IV lengths if
  cheap), additional authenticated data, and 16-byte tags (shorter tags on request). Tag verification must be
  constant-time and must fail closed.
- A streaming interface (init, update over many buffers, finalize producing or checking the tag), because
  database blocks and Parquet pages are encrypted piecewise; plus a one-shot call.
- Works natively on the libOS lane and freestanding (Helios), constant-time (no table-based AES leaking through
  the cache); AES-NI / ARMv8 crypto instructions where present.
- A cryptographically secure random source for nonces and salts on every lane (`runtime.entropy()` may
  already be enough: please confirm it is a CSPRNG on libOS and freestanding).

Where DuckDB uses it:
- **Encrypted database files**: `ATTACH 'f.duckdb' (ENCRYPTION_KEY ...)` encrypts every block, the WAL and temporary
  files (src/common/encryption_state.cpp, encryption_key_manager.cpp, src/storage/storage_manager.cpp). GCM is the
  default cipher.
- **Parquet modular encryption** (extension/parquet/parquet_crypto.cpp): AES_GCM_V1 encrypts footer and pages
  with AES-GCM.

Related, for you to decide whether to fold in: DuckDB's file encryption also offers AES-CTR (`CipherType` GCM, CTR,
CBC in src/include/duckdb/common/encryption_types.hpp); Parquet's AES_GCM_CTR_V1 uses CTR for page data; key
derivation uses SHA-256 and PBKDF2 (HMAC-SHA-256). We would take those from the runtime too if you add them.

Questions: is this in plan (or is the full edition's cipher support coming to the runtime that Lite users and
Helios get), under which module, and when? Until it lands, loup-duckdb's encryption tasks (E13, E23, E33) wait.
