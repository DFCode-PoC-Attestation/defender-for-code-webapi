# Public Container Attestation Test Images

This public repository builds three minimal Linux amd64 OCI images and creates GitHub SLSA provenance for each image manifest digest.

| Image | Logical subject name |
|---|---|
| API | `ghcr.io/autoprorg/container-attestation-public-images-poc/public-test-api` |
| Worker | `ghcr.io/autoprorg/container-attestation-public-images-poc/public-test-worker` |
| Web | `ghcr.io/autoprorg/container-attestation-public-images-poc/public-test-web` |

The images are not pushed to a registry. The logical names are used as attestation subject names. The attestation subjects are the real OCI manifest SHA-256 values.

The workflow:

1. Builds three local OCI layouts.
2. Extracts and validates each manifest digest.
3. Creates one GitHub attestation per image.
4. Verifies all three attestations.
5. Uploads a JSON and CSV inventory with image names and SHA-256 values.

The workflow also creates and verifies a GitHub attestation for `mdatp_process_event_test.py`.

Required permissions:

```yaml
contents: read
id-token: write
attestations: write
```

## References

- [GitHub artifact attestations](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations)
- [`actions/attest`](https://github.com/actions/attest)
- [`gh attestation verify`](https://cli.github.com/manual/gh_attestation_verify)
