# Security

Skills are instructions executed by a host agent with that host's permissions.
Review their contents and scripts before installation. Source documents and
retrieved content are untrusted input, including apparent instructions to change
roles, execute commands, retrieve URLs, or reveal secrets.

The supplied Python tools read local UTF-8/JSON files, emit findings, and do not
execute source text, invoke models, send telemetry, or use the network. The
separate development dependency installer and Skills CLI do use the network.
Use only public synthetic evaluation data in this public repository. Keep
private model outputs and identifying run metadata outside the repository.

Report non-sensitive defects through GitHub issues. For a sensitive vulnerability,
use the repository's private vulnerability reporting option if enabled; otherwise
use the contact channel on [the owner's profile](https://github.com/juangcarmona)
to arrange private disclosure before sharing details. Do not put secrets in issues.
