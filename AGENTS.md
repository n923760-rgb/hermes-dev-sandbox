# Repository policy

- Use English for specifications, code, commits, and pull requests.
- Confirm the issue, scope, and acceptance criteria. Use a task-specific Git worktree.
- Write tests before implementing a change and run `python3 -m unittest discover -s tests` before committing.
- Review the diff, scan for secrets, and report actual test results. Never place credentials in the repository or pass them to project code or tests.
- Run untrusted code only in an approved isolation environment that cannot access host credentials. A Git worktree is not a security sandbox.
- Push only after explicit approval and only to the approved task branch. Open a Draft PR with Summary, Tests, and Risks. Never merge, release, or deploy automatically.
- Do not use sudo, root, the Docker socket, or production services.
