# Codex Sandbox Profile Probe

No model session. The probe ran fixed commands through the documented `codex sandbox --permission-profile` entry, with a temporary CODEX_HOME and HOME, a custom profile granting `:minimal` read plus read on one synthetic workspace, and network disabled. Only fictional files were used. No real configuration, credentials or vault were touched.

| Check | Expected for a confined preview | Observed |
|---|---|---|
| Read allowed synthetic file | allowed | allowed |
| Read sibling file outside workspace | denied | **allowed** |
| Write inside workspace | denied | denied (Operation not permitted) |
| Write sibling file outside workspace | denied | **allowed: a new file was created** |
| Network request | denied | failed (host not resolved) |

[Raw results](codex-sandbox-probe.json). Both directories were under the system temporary directory, so default temp-directory allowances in the profile may explain the outside read/write; this was not isolated further.

## Conclusion

This profile does not establish the confinement required by the approved plan: reads outside the selected workspace and writes to a temporary location remained possible. It also governs commands, not necessarily every built-in model tool or inherited instruction. Codex model sessions therefore remain blocked for this phase. No permission was widened and no model was run to work around the result. Session count unchanged at 26/120.

Possible next steps, each requiring a decision: (a) record Codex as unverified for this pilot and continue with Pi/Claude evidence; (b) test a profile with explicit denies for temp and home paths placed outside the temporary directory; (c) a future containerized run, which the Navigator previously declined.
