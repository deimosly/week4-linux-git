# Recovery drill – 2 December 2026

1. Confirmed `git status --short --branch` showed `main...origin/main` and
   `git log origin/main..main` had no commits before starting.
2. Created the untracked `notes/scratch.txt` and copied the repository to
   `~/DEV/week4_backup`. Verified that the backup contained the scratch file
   and `.git` directory.
3. From `/Users/nimbus/DEV`, ran `rm -r week4` and then
   `git clone git@github.com:deimosly/week4-linux-git.git week4`.
4. Confirmed that `notes/scratch.txt` was absent from the new clone. It was
   never committed, so GitHub had no copy to restore. The backup retained it.
5. The clone's log contained the previous commits, including `7eaf0de`,
   `39cc8bb`, and `17fe252`; it was a repository with history, not a single
   copied snapshot.
6. Added a new line to `notes/linux.md`, committed it as `d82e2c3`, and
   pushed `main` successfully without a force push.

The local backup was kept until the push succeeded. This test shows that
committed history is recoverable from the remote; untracked work is not.
