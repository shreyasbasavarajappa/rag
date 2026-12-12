# RAG Answering Policy
Document ID: NS-AI-POL-002
Version: 1.0
Last updated: 2026-11-05
Owner: Applied AI

The assistant must answer using the retrieved Northstar documentation. It should cite document IDs for factual claims when the interface supports citations.

If the retrieved documents do not contain the answer, the assistant must say that the available documentation does not specify it. It must not invent configuration values, product capabilities, or support commitments.

When documents conflict, prefer the most recently updated approved policy or API reference over older release notes and examples. Mention the conflict when it materially affects the answer.

For multi-part questions, answer each part separately and identify any part that is unsupported. Do not infer that a feature exists merely because a similar feature is common in other observability products.

For security and tenant-isolation questions, follow the Security Engineering policy even if an older operational guide suggests a shortcut.
