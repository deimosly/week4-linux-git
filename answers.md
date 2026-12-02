# Week 4 – Linux and Git notes

Review these assistant-prepared notes and rewrite any answer that does not match
your own commands or understanding before submitting.

## Task 1.1 – Research

`pwd` prints the current directory; `ls -a` lists entries, including hidden
ones; `cd` changes the current directory. `mkdir` creates a directory, `touch`
creates an empty file, `cp` copies, and `mv` moves or renames. `rm`, `rmdir`,
and `rm -r` can delete data. `cat` prints a file. The delete commands deserve
a checked path because they do not move files to a recycle bin.

## Task 1.2 – Experiment

An absolute path starts at `/`; a relative path starts from the current
directory. `..` refers to the parent and `~` to the home directory. Hidden
entries such as `.git` are visible with `ls -a`.

## Task 1.3 – Practical Challenge

The practice tree is recorded in `structure.txt`. Its older contents should
be compared with the current tree because some paths have since moved.

## Task 2.1 – Research

`mkdir -p` creates missing parent directories, while plain `mkdir` needs the
parent to exist. `cp -r` copies a directory tree; `mv` changes its path.
`>` replaces a file's contents and `>>` appends. `cat file` reads a file,
whereas `cat > file` writes terminal input into it.

## Task 2.2 – Experiment

The `~/dev_lab/DEV` copy contains week1–week4 directories. The `~/DEV` copy
contains repositories for Week 1 and Week 4. These are separate paths; a
command run in one does not automatically change the other.

## Task 2.3 – Practical Challenge

The Week 4 repository contains `data/`, `notes/`, and `src/`. Check `pwd`
before copying or deleting because a relative destination depends on it.

## Task 3.1 – Research

An SSH key pair has a public key and a private key. The public key can be
registered with GitHub; the private key stays on this computer. A host key
fingerprint identifies the server key. The exact authentication response here
was: “Hi deimosly! You've successfully authenticated, but GitHub does not
provide shell access.”

## Task 3.2 – Experiment

`ssh -T git@github.com` authenticated as `deimosly` on 2 December 2026. It
confirmed key-based access, not permission to open a shell on GitHub.

## Task 3.3 – Practical Challenge

The Week 4 remote is `git@github.com:deimosly/week4-linux-git.git`. No key
files or tokens belong in this repository.

## Task 4.1 – Research

`.git` stores repository history and configuration. `git status` shows working
changes; `git add` stages a snapshot; `git commit` records staged content.
`git branch --show-current` reports the branch. Deleting `.git` leaves the
ordinary files but removes local history and Git configuration.

## Task 4.2 – Experiment

The local Week 4 branch is `main` and tracks `origin/main`. A clean status only
says there are no uncommitted local changes; a fetch is needed to refresh
knowledge of the remote.

## Task 4.3 – Practical Challenge

The repository's `.gitignore` excludes Python bytecode, a virtual environment,
logs, and `.DS_Store`. It does not erase files already tracked by Git.

## Task 5.1 – Research

`git remote add origin URL` records a remote in `.git/config`.
`git push -u origin main` uploads the branch and sets upstream tracking.
`git fetch` updates remote-tracking references without changing the working
files; `git pull` also integrates changes into the current branch. A push
uploads committed history, not every local file.

## Task 5.2 – Experiment

The public repository is https://github.com/deimosly/week4-linux-git. The
remote uses SSH for writes; a reader can clone its public HTTPS URL.

## Task 5.3 – Practical Challenge

`repositories.md` records repository links, branch names, commit history, and
remotes. Run `git fetch` before comparing local and remote history.

## Challenge 1 – One Week, One Repository

The Week 2 repository has a README, one Python program, and `.gitignore`.
The program was filled in during this repair; it must be committed and pushed,
then tested in a fresh clone. A clone proves the pushed files can be retrieved;
it does not prove that every possible input works.

## Challenge 2 – The Disaster Drill

See `recovery.md`. An untracked file is not restored by cloning because Git
only records committed content.

## Challenge 3 – A README a Stranger Can Follow

See `readme_check.md` for the clone and run check.

## Part 7 – Questions to Answer

1. `cp` leaves the source in place; `mv` removes it from the old path. An existing destination needs care because it may be replaced or treated as a directory.
2. `rm` unlinks files directly rather than placing them in a recycle bin, so check the path before using it.
3. `/Users/nimbus/DEV/week4` is absolute; `notes/linux.md` is relative to the repository root.
4. `~` expands to the home directory; `/` is the filesystem root.
5. `mkdir -p` also creates missing parents and accepts an existing directory.
6. Plain `ls` hides dot-prefixed entries; `ls -a` reveals `.git` and `.gitignore`.
7. `>` truncates an existing file; `>>` appends.
8. `cat file` reads; `cat > file` writes input to the named file.
9. The public SSH key may be copied to GitHub; the private key must stay private.
10. A fingerprint summarizes a host key so it can be checked before trusting a connection.
11. `ssh -T git@github.com` tests authentication; GitHub does not offer a shell through it.
12. `.git` holds history and configuration; deleting it leaves ordinary files but loses local Git state.
13. The working tree, index, and commit history are distinct; `git add` stages and `git commit` records.
14. `git diff` shows unstaged edits; `git diff --staged` shows staged edits.
15. A commit includes its parent reference, author information, timestamp, and message along with a tree of files.
16. `HEAD` identifies the checked-out commit or branch and moves when that branch gets a new commit.
17. `git remote add origin` stores a remote URL in `.git/config`.
18. `-u` also sets the branch's upstream so later push and pull commands can omit arguments.
19. `git status` compares against the last fetched remote-tracking reference, which can be stale.
20. `fetch` downloads references and objects; `pull` fetches and then integrates.
21. Secrets remain recoverable in published history even after a later deletion commit.
22. A directory is a folder; a Git repository has `.git` history; a remote repository is another copy accessed over a network.
23. Separate weekly repositories keep each assignment's history and files easy to inspect.
24. If push asks for a password, inspect `git remote -v`, key setup, and `ssh -T git@github.com` first.
