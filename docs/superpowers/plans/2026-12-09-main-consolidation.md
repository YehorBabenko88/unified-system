# Main consolidation implementation plan

**Goal:** Publish a tested source baseline and leave one active branch, preserving all historical source.
**Architecture:** Restore the most recent review source as an experimental infrastructure baseline, retain main's accepted Grid/Math/Terminan/Unified ownership, and preserve superseded proposals in immutable archive tags. Keep the existing logical market_data protocol identifier for Grid to avoid silently rewriting stored contracts.
**Tech stack:** Python 3.11+, unittest, Git, GitHub Actions. No production service or database operation.
**Authorization:** User approved the preceding audit recommendations and authorized publication to main on 2026-12-09.

## Tasks

- [ ] Preserve every original branch HEAD and PR metadata; create and verify a complete Git bundle and remote archive tags before cleanup.
- [ ] Restore source from review/r41-uni-absorption, merge current main documentation without reverting accepted ownership, add packaging and current usage instructions.
- [ ] Correct the capability catalog and centralize repository identities; reproduce failures before fixes and preserve refusal/security assertions.
- [ ] Run the complete root suite in an isolated environment, fix reproducible source issues, distinguish dependency/environment errors and platform skips.
- [ ] Make current CI reproducible; separate historical cross-repository replay workflows from the source baseline qualification.
- [ ] Review the final change, publish through an exact-head PR, run hosted checks, and merge only after required source checks pass.
- [ ] Close superseded proposal PRs after history preservation; delete remote branch refs with expected-SHA leases, verify only main remains and publish a cleanup receipt.

## Acceptance and limits

Every original HEAD must remain reachable from an immutable remote tag. All automatic current baseline checks must pass. Historical replay and physical installation are separate evidence and cannot be relabelled as successful. Original data, services, credentials and trading remain untouched. Unintegrated source is archived rather than declared obsolete by age.
