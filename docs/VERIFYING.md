<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Check who signed it

The owner signs what enters a release branch, with one of the SSH keys in [KEYS.asc](../KEYS.asc). A signed merge covers the commits below it, which may have no signature of their own. Compare the keys with the signing keys that GitHub gives for the owner:

```sh
curl -s https://api.github.com/users/sebastienrousseau/ssh_signing_keys
```

Then let git check a commit against the file:

```sh
git -c gpg.ssh.allowedSignersFile=KEYS.asc verify-commit HEAD
```

Good looks like `Good "git" signature for sebastienrousseau@users.noreply.github.com`.

Night branches (`night/…`) hold work in progress and are not signed. No version has been released yet. When one is, its tag is checked the same way with `verify-tag`.
