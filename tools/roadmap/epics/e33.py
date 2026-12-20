"""E33 Cryptography: digests, AES for encrypted files, signatures (roadmap source; see tools/roadmap/roadmap_data.py for the conventions)."""

from epics._common import F, T

MB = 'third_party/mbedtls/library/'

EPIC = {
    "key": 'E33', "title": 'E33 Cryptography: digests, AES for encrypted files, signatures',
    "start": '2027-05-03', "end": '2027-08-27',
    "segments": [
        {"key": 'E33.s1', "title": 'Design and digests', "items": [
            ('E33.1', 'Design: the crypto interface and the encryption provider model', T, 'p1',
             'Upstream: third_party/mbedtls/mbedtls_wrapper.cpp, third_party/mbedtls/include/mbedtls_wrapper.hpp, '
             'src/common/encryption_state.cpp, src/include/duckdb/common/encryption_state.hpp. '
             'Loup: source/lib/crypto/crypto.loup, source/common/encryption_state.loup. '
             'A design note. What DuckDB calls (MbedTlsWrapper): SHA1State, SHA256State (AddBytes, AddSalt, '
             'FinishHex, FinalizeDerivedKey), ComputeSha256Hash, ToBase16, IsValidSha256Signature, '
             'AESStateMBEDTLS (GCM and CTR with 128/192/256-bit keys, AAD, Process, Finalize, tag), '
             'SecureClearData and random data. Not called in-tree and dropped: Hmac256 (only httpfs uses it), the '
             'rest of mbedtls (platform, PSA, cipher modes other than GCM/CTR); PBKDF2 exists in v1.5.6 only as a '
             'KeyDerivationFunction name in encryption_types.cpp, the one KDF implemented is SHA-256. The '
             'provider model: upstream picks mbedtls (read-only unless force_mbedtls_unsafe) or OpenSSL from '
             'httpfs (out of scope, D1) through EncryptionUtil; decide that loup-duckdb behaves like a reference '
             'build without httpfs by default, so errors and settings match, and how the runtime AES-GCM (ask '
             'A4) is registered. The EncryptionState virtual interface becomes a Loup interface. '
             'Depends on: E01, E02. '
             'Done when: the note is reviewed by the lead.'),
            ('E33.2', 'MD5 in the crypto layer: md5.test on the E00.46 port', T, 'p2',
             'Loup: source/common/crypto/md5.loup. '
             'The MD5 port itself moved to E00.46 (decided 2026-12-19: the runner needs it first). Here: fold it '
             'into the crypto layer of E33.1 next to SHA-1 and SHA-256, and check the SQL functions md5(), '
             'md5_number() and md5_number_lower/upper (src/function/scalar/string/md5.cpp, E18.36) on it. '
             'Depends on: E33.1, E00.46. '
             'Tests: test/sql/function/string/md5.test. '
             'Done when: RFC 1321 vectors pass and md5.test passes unchanged.'),
            ('E33.3', 'SHA-1', F, 'p1',
             'Upstream: ' + MB + 'sha1.cpp, third_party/mbedtls/include/sha1_alt.h. '
             'Loup: source/lib/crypto/sha1.loup. '
             'SHA1State for sha1() (src/function/scalar/string/sha1.cpp, E18): Loup Lite has no SHA-1, so a '
             'Loup implementation here unless the runtime adds it. '
             'Depends on: E33.1. '
             'Tests: test/sql/function/string/sha1.test. '
             'Done when: FIPS 180-4 vectors pass and sha1.test passes unchanged.'),
            ('E33.4', 'SHA-256 on loup.crypto.hash', F, 'p1',
             'Upstream: ' + MB + 'sha256.cpp, ' + MB + 'md.cpp, third_party/mbedtls/include/sha256_alt.h. '
             'Loup: source/lib/crypto/sha256.loup. '
             'SHA256State and ComputeSha256Hash over loup.crypto.hash (already in Lite): sha256() '
             '(src/function/scalar/string/sha256.cpp, E18), the database identifier and key checks in '
             'src/storage/storage_manager.cpp, key derivation (E33.5) and extension signature hashing in '
             'src/main/extension/extension_load.cpp. '
             'Depends on: E33.1. '
             'Tests: test/sql/function/string/sha256.test. '
             'Done when: FIPS 180-4 vectors pass and sha256.test passes unchanged.'),
            ('E33.5', 'Key derivation, key cache, key wiping and encryption metadata', F, 'p1',
             'Upstream: src/common/encryption_key_manager.cpp, src/include/duckdb/common/encryption_key_manager.hpp, '
             'src/common/encryption_functions.cpp, src/include/duckdb/common/encryption_functions.hpp, '
             'src/common/encryption_types.cpp, src/include/duckdb/common/encryption_types.hpp. '
             'Loup: source/common/encryption_key_manager.loup, source/common/encryption_functions.loup, '
             'source/common/encryption_types.loup. '
             'EncryptionKeyManager: base64 key decoding with the raw-string fallback, KDF = SHA-256 over the '
             '16-byte database identifier salt and the key, derived keys cached in the object cache under '
             'random key ids, and SecureClearData wiping of every user and derived key copy (a wipe the compiler '
             'may not remove); EncryptionEngine with AAD and temporary-file keys; EncryptionTypes cipher, '
             'version (v0, v1) and KDF names, nonce sizes (12 for GCM, 16 for CTR) and the deprecated layout, '
             'tag and canary. '
             'Depends on: E33.4. '
             'Done when: the ported key wiping test (E33.11) passes and derived keys equal the reference for a '
             'key corpus.'),
        ]},
        {"key": 'E33.s2', "title": 'Ciphers, randomness and signatures', "items": [
            ('E33.6', 'AES-GCM adapter over the runtime and secure randomness', F, 'p1',
             'Loup: source/lib/crypto/aes_gcm.loup. '
             'AESStateMBEDTLS for GCM on loup.crypto\'s AES-GCM (constant-time and streaming asked of Loup as A9, '
             'accepted in E36.11, reached through E36.2; E33.7 if declined): InitializeEncryption/Decryption with nonce, '
             'key and AAD, streaming Process, Finalize writing the 16-byte tag and constant-time tag check on '
             'decryption, the reference errors for wrong keys; GenerateRandomData from the runtime CSPRNG, and the '
             'insecure RandomEngine fallback allowed only under force_mbedtls_unsafe (InternalException '
             'otherwise). Consumers: block encryption in src/storage/single_file_block_manager.cpp, the WAL '
             '(src/storage/write_ahead_log.cpp, src/storage/wal_replay.cpp), temporary files, and Parquet modular '
             'encryption (extension/parquet/parquet_crypto.cpp, nonce then ciphertext then tag). Ciphertext and '
             'tags must equal the reference byte for byte for the same key, nonce and AAD. Depends on ask A4. '
             'Depends on: E33.1, E33.5. '
             'Done when: NIST GCM vectors pass and E33.12 interchange holds for GCM.'),
            ('E33.7', 'If ask A9 is declined: AES-GCM in source/lib/crypto', F, 'p3',
             'Upstream: ' + MB + 'aes.cpp, ' + MB + 'gcm.cpp, ' + MB + 'cipher.cpp, ' + MB + 'cipher_wrap.cpp, '
             + MB + 'constant_time.cpp, ' + MB + 'platform_util.cpp. '
             'Loup: source/lib/crypto/aes.loup, source/lib/crypto/gcm.loup. '
             'If ask A9 is declined: AES-128/192/256 key schedules and block encryption without secret-dependent '
             'table lookups, GHASH, GCM with streaming and AAD, a CSPRNG over platform entropy (E01), behind the '
             'E33.6 interface. '
             'Depends on: E33.6. '
             'Done when: NIST GCM vectors pass and E33.12 interchange holds on this implementation.'),
            ('E33.8', 'AES-CTR for CTR-encrypted databases', F, 'p1',
             'Loup: source/lib/crypto/aes_ctr.loup. '
             'ENCRYPTION_CIPHER \'CTR\' (accepted by src/storage/storage_manager.cpp, handled in '
             'src/storage/wal_replay.cpp): CTR with a 16-byte IV and mbedtls\'s 128-bit big-endian counter '
             'increment, no tag. On loup.crypto\'s cipher/aesctr, streaming over bytes (ask A9), or E33.7\'s AES if A9 is declined; check that '
             'its counter increment equals mbedtls\'s. '
             'Depends on ask A4. '
             'Depends on: E33.6. '
             'Done when: NIST CTR vectors pass and E33.12 interchange holds for CTR.'),
            ('E33.9', 'Encryption provider selection and force_mbedtls_unsafe', F, 'p1',
             'Loup: source/main/encryption_provider.loup. '
             'DatabaseInstance::GetEncryptionUtil and GetMbedTLSUtil (src/main/database.cpp, E24) on the E33.1 '
             'decision: without an OpenSSL-class provider a write to an encrypted database or Parquet file raises '
             'the reference InvalidConfigurationException ("DuckDB currently has a read-only crypto module '
             'loaded ...") unless READ_ONLY or SET force_mbedtls_unsafe = true; the force_mbedtls_unsafe setting '
             '(src/main/settings/custom_settings.cpp); and a documented option to register the runtime AES-GCM as '
             'the secure provider. '
             'Depends on: E33.6, E24. '
             'Tests: test/sql/attach/attach_encryption_fallback_readonly.test. '
             'Done when: the read-only, forced and secure-provider paths behave as the reference without and '
             'with httpfs respectively.'),
            ('E33.10', 'RSA signature verification for extension signing', F, 'p3',
             'Upstream: ' + MB + 'rsa.cpp, ' + MB + 'rsa_alt_helpers.cpp, ' + MB + 'bignum.cpp, ' + MB + 'bignum_core.cpp, '
             + MB + 'pk.cpp, ' + MB + 'pk_wrap.cpp, ' + MB + 'pkparse.cpp, ' + MB + 'pem.cpp, ' + MB + 'asn1parse.cpp, '
             + MB + 'asn1write.cpp, ' + MB + 'base64.cpp, ' + MB + 'oid.cpp, ' + MB + 'platform.cpp. '
             'Loup: source/lib/crypto/rsa_verify.loup. '
             'IsValidSha256Signature: PEM public key parsing and RSA-2048 PKCS#1 v1.5 verification of the '
             'two-level SHA-256 hash that src/main/extension/extension_load.cpp computes. Only reached when '
             'loadable extensions exist (D7); kept so allow_unsigned_extensions and signature errors behave as in '
             'the reference. '
             'Depends on: E33.4. '
             'Done when: the ported test/mbedtls/test_mbedtls.cpp (E33.11) passes.'),
        ]},
        {"key": 'E33.s3', "title": 'Tests, interchange, performance and leaks', "items": [
            ('E33.11', 'tests/unit/crypto: vectors and ported C++ tests', T, 'p1',
             'Loup: tests/unit/crypto. '
             'NIST and RFC vectors for MD5, SHA-1, SHA-256, AES-GCM and AES-CTR; ported '
             'test/encryption/test_encryption_key_wiping.cpp (key bytes zeroed after use) and '
             'test/mbedtls/test_mbedtls.cpp (signature of test/mbedtls/dummy_file with test/mbedtls/public.pem). '
             'Depends on: E33.5, E33.10. '
             'Tests: test/encryption/test_encryption_key_wiping.cpp, test/mbedtls/test_mbedtls.cpp. '
             'Done when: all pass on the host.'),
            ('E33.12', 'Encrypted file interchange with the reference', T, 'p1',
             'Loup: tests/compat/encryption. '
             'Nearly every upstream encryption test (test/sql/copy/encryption, test/sql/storage/encryption, '
             'test/sql/attach encryption files, the Parquet encryption files) starts with `require httpfs` and is '
             'skipped by an unchanged runner, and test/configs/encryption.json loads httpfs statically. So the '
             'measure is interchange with the reference build (with httpfs, or with force_mbedtls_unsafe): '
             'databases encrypted with GCM and CTR at encryption versions v0 and v1 including WAL and temporary '
             'files, and encrypted Parquet, written by each side and read by the other, and identical bytes for '
             'identical nonces. '
             'Depends on: E33.6, E33.8, E33.9, E13, E23. '
             'Tests: test/sql/copy/encryption, test/sql/storage/encryption, test/sql/copy/parquet/parquet_encryption.test. '
             'Done when: every interchange case passes, and the listed suites pass under a runner configuration '
             'that treats the Loup provider as httpfs\'s crypto module (recorded separately in tests/compat).'),
            ('E33.13', 'Digest and encryption performance and leak check', T, 'p2',
             'Loup: tests/compat/perf, tools/leakcheck. '
             'md5/sha256 over 100M strings, and TPC-H SF1 on an encrypted database against the reference with '
             'force_mbedtls_unsafe; a leak check (E35) of 1,000 attach/detach cycles of encrypted databases that '
             'also verifies the key cache is emptied and wiped. '
             'Depends on: E33.12, E35. '
             'Tests: test/sql/copy/encryption/tpch_sf1_encrypted.test_slow. '
             'Done when: within 1.5x of the reference and zero leaked bytes.'),
        ]},
    ],
}
