# Add this benchmark to your existing GitHub repository

1. Extract the ZIP. It contains a single `benchmark/` directory.
2. Open `https://github.com/FedericoBiasin/chatgpt-rebus-evaluation` in a browser and sign in.
3. Select **Add file → Upload files**. Drag the `benchmark` directory (or its contents while preserving the `benchmark/` prefix). On GitHub verify the files land under `benchmark/data`, `benchmark/scripts`, `benchmark/fixtures`, etc.; do **not** overwrite the main README or existing `cases/`, `docs/`, `evidence/`.
4. Commit with message `Add reproducible symbolic rebus evaluation pilot`.
5. Open `benchmark/README.md` in your repository to confirm the tables and links work.
6. In the **main** `README.md`, add:

   `## Reproducible evaluation pilot`  
   `Eight new, unrun symbolic composition tests with a deterministic scorer and documented fixtures: [benchmark/README.md](benchmark/README.md). Historical image-based cases remain separate.`

7. For actual model results, record a raw `outputs.jsonl` and run metadata; do not publish secrets or user-private data.
