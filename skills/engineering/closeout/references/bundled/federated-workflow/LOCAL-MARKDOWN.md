# Local Markdown tickets

Local Markdown is a provider representation of the same contract. The profiles, results, and pack are those of the [assembly contract](WORK-TRACKER-CONTEXT-ASSEMBLY.md):

1. Resolve the requested file to one permanent reference: portable Repository ID, repository-relative path, and heading anchor when the record is a section. Recognize a role only from the explicit document contract, role field, headings, and relationships written by the producing workflow. No compatible role is `Incomplete`, unless the profile accepts a root without one; conflicting roles or roots are `Ambiguous`.
2. Read the entire root file and every required linked artifact file. Human-visible comments are the append-only comment sections or linked comment records an artifact declares; with none declared, the comment set is empty. An excerpt, cached copy, rendered preview, or search snippet is never a body or comment record.
3. Follow every explicit Parent, Authority Sources, Blocked by, owning Map, child, Map-index, and canonical pointer reference. Enumerate every entry of a declared directory, index, or search result used as a relationship set; an incomplete enumeration is `Incomplete`, like unfinished pagination.
4. Recognize an accepted Resolution only in a final `## Resolution` record written by the producing workflow, with a permanent file-and-anchor reference. A `## Resolution draft` is not accepted authority. Succession works as on a real tracker.
5. Assemble the selected profile from those records and classify it under the shared rules.

The producing workflow decides where files and fields are written. This contract decides what a complete read means.
