# Public report format v1

The JSON Schema in schemas/report-v1.schema.json defines a public report record. The example is fictional and must never be counted as a real finding.

Use a stable identifier per finding and supersedes for a previous record when publishing a material status change. Keep source verification separate from owned-component exposure. Unknown is not safe. Urgency is a human-reviewed recommendation, not authorization.

Validate against JSON Schema Draft 2020-12 with format checking enabled. Schema validity does not verify claims, source authenticity, or proof correctness. Human review must confirm evidence and redact sensitive content before publication. Production authorization is deliberately outside this report schema.

No network access, scanning, wallet operations or enforcement are part of this format.
