# Examples

Run on a repo, a skill writes its output into `<repo>/codebase-docs/`, next to the code. Each folder
here is a copy of that output for a public repo, so you can see what you get without running it.

| Example | Skill | Start at |
|---|---|---|
| [shopizer](shopizer/) | `/codebase-docs:spring` | [0-overview.md](shopizer/codebase-docs/0-overview.md) |
| [serverless-graalvm-demo](serverless-graalvm-demo/) | `/codebase-docs:java-lambda` | [0-overview.md](serverless-graalvm-demo/codebase-docs/0-overview.md) |

Each `SOURCE` file names the upstream repo and the commit the docs were made from. Citations such as
`Foo.java:42` refer to that commit.

The whole folder is kept, not only the docs: its `.work/` folder holds `graph.json`, the digest,
`prompt.md`, the model's `answer.md` and `citations.md`, which show each stage.

## Updating an example

The output is generated: never edit it by hand. A run makes one paid model call, so do it on purpose,
not in CI.

1. Clone the upstream repo into a folder with the example's name (the folder name becomes the docs
   title), and check out the commit in `SOURCE`, or a newer one.
2. Run the skill in that clone.
3. Replace `examples/<name>/codebase-docs/` with the clone's `codebase-docs/`, and update `commit:`
   in `SOURCE` if you used a newer one.
4. Rebuild the pages in place, so links point at files that exist here, not in the clone (no model call):
   `.venv/Scripts/python codebase_docs/core/docs.py examples/<name>/codebase-docs/.work/graph.json --answer examples/<name>/codebase-docs/.work/answer.md -o examples/<name>/codebase-docs --source-url <repo>/blob/<commit>`,
   with `repo` and `commit` from `SOURCE`, so code links open the code on GitHub. Copy without the clone's `.gitignore`.
5. Update the example's numbers in the top-level README if they changed.
