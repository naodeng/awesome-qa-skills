"""Apply the selected reasoning effort and sandbox to skill-up Codex calls."""
import json
import os
import sys


def main():
    args = sys.argv[1:]
    executable = os.environ["QA_CODEX_EXECUTABLE"]
    if not args or args[0] != "exec":
        os.execv(executable, [executable, *args])
    effort = os.environ["QA_CODEX_EFFORT"]
    if effort not in ("low", "medium", "high", "xhigh", "max"):
        raise SystemExit("Unsupported reasoning effort")
    resume = len(args) > 1 and args[1] == "resume"
    clean = []
    model = None
    index = 0
    while index < len(args):
        value = args[index]
        if value == "--dangerously-bypass-approvals-and-sandbox":
            index += 1
            continue
        if value.startswith("--dangerously-") or value == "--yolo":
            raise SystemExit("Unsafe Codex option")
        if value in ("--sandbox", "-s"):
            if index + 1 >= len(args) or args[index + 1] != "workspace-write":
                raise SystemExit("Unsupported sandbox mode")
            index += 2
            continue
        if value in ("-m", "--model") and index + 1 < len(args):
            model = args[index + 1]
        clean.append(value)
        index += 1
    if not resume:
        clean[1:1] = ["--sandbox", "workspace-write"]
    event = {"operation": "resume" if resume else "exec", "model": model,
             "reasoning_effort": effort, "sandbox_mode": "workspace-write"}
    with open(os.environ["QA_CODEX_INVOCATION_LOG"], "a", encoding="utf-8") as log:
        log.write(json.dumps(event) + "\n")
    command = [executable, "-c", 'sandbox_mode="workspace-write"',
               "-c", "model_reasoning_effort=" + json.dumps(effort), *clean]
    env = dict(os.environ)
    for key in ("BASH_ENV", "QA_CODEX_EXECUTABLE", "QA_CODEX_EFFORT", "QA_CODEX_INVOCATION_LOG"):
        env.pop(key, None)
    os.execve(executable, command, env)


if __name__ == "__main__":
    main()
